"""Các bước đăng nhập: đúng mật khẩu, đúng mã, rồi đổi mật khẩu tạm nếu có."""

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core import totp
from app.core.config import settings
from app.core.database import redis_client
from app.core.google import GoogleAccount
from app.core.security import (
    create_access_token,
    create_ticket,
    hash_password,
    read_ticket,
    verify_password,
)
from app.models import User
from app.schemas.auth import NextStepResponse, TokenResponse, TotpSetupResponse
from app.services import code_service
from app.services.auth_service import (
    EmailAlreadyUsedError,
    InvalidTicketError,
    find_by_email,
)


class GoogleNotAllowedError(Exception):
    """Email của tài khoản CMS, hoặc đã nối với một tài khoản Google khác."""


class SamePasswordError(Exception):
    """Mật khẩu mới trùng mật khẩu tạm."""


async def start_login(
    user: User, google_sub: str | None = None
) -> TokenResponse | NextStepResponse:
    """Bước 1 đã xong: khách thì gửi mã qua email, CMS thì hỏi mã trong app."""
    if not settings.login_code_required:
        return TokenResponse(access_token=create_access_token(user.id))

    ticket = create_ticket("login", {"user_id": user.id, "google_sub": google_sub})
    if user.role == "customer":
        await code_service.send_code("login", user.email)
        return NextStepResponse(ticket=ticket, method="email")
    return NextStepResponse(
        ticket=ticket, method="app" if user.totp_enabled else "app_setup"
    )


async def start_google_login(
    session: AsyncSession, account: GoogleAccount
) -> TokenResponse | NextStepResponse:
    """Khách mới thì tạo tài khoản và vào luôn. Khách cũ thì phải nhập mã."""
    user = await session.scalar(select(User).where(User.google_sub == account.sub))
    if user is None:
        user = await find_by_email(session, account.email)

    if user is not None:
        if user.role != "customer" or user.google_sub not in (None, account.sub):
            raise GoogleNotAllowedError
        return await start_login(user, account.sub)

    user = User(
        email=account.email,
        google_sub=account.sub,
        full_name=account.full_name,
        role="customer",
    )
    session.add(user)
    try:
        await session.commit()
    except IntegrityError as error:
        await session.rollback()
        raise EmailAlreadyUsedError from error
    return TokenResponse(access_token=create_access_token(user.id))


async def read_login_ticket(session: AsyncSession, ticket: str) -> tuple[User, dict]:
    data = read_ticket(ticket, "login")
    user = await session.get(User, data["user_id"]) if data else None
    if data is None or user is None:
        raise InvalidTicketError
    return user, data


async def setup_totp(session: AsyncSession, ticket: str) -> TotpSetupResponse:
    """Lần đầu vào CMS: tạo khóa để hiện mã QR. Đã bật rồi thì không cho xem lại."""
    user, _ = await read_login_ticket(session, ticket)
    if user.role == "customer" or user.totp_enabled:
        raise InvalidTicketError
    if user.totp_secret is None:
        user.totp_secret = totp.new_secret()
        await session.commit()
    return TotpSetupResponse(
        secret=user.totp_secret,
        uri=totp.build_uri(user.totp_secret, user.email),
    )


async def check_app_code(user: User, code: str) -> None:
    """So mã trong Google Authenticator. Tối đa 5 lần sai trong 10 phút."""
    tries_key = f"totp_tries:{user.id}"
    tries = await code_service.count_up(tries_key, code_service.CODE_SECONDS)
    if tries > code_service.MAX_TRIES or user.totp_secret is None:
        raise code_service.InvalidCodeError
    if not totp.is_valid_code(user.totp_secret, code):
        raise code_service.InvalidCodeError
    # Mỗi mã chỉ dùng một lần
    if not await redis_client.set(f"totp_used:{user.id}:{code}", 1, nx=True, ex=120):
        raise code_service.InvalidCodeError
    await redis_client.delete(tries_key)


async def finish_login(
    session: AsyncSession, ticket: str, code: str
) -> TokenResponse | NextStepResponse:
    """Bước 2: đúng mã thì trả về token, hoặc yêu cầu đổi mật khẩu tạm."""
    user, data = await read_login_ticket(session, ticket)

    if user.role == "customer":
        await code_service.check_code("login", user.email, code)
        if data["google_sub"] and user.google_sub is None:
            user.google_sub = data["google_sub"]  # lần sau bấm Google là nhận ra
    else:
        await check_app_code(user, code)
        user.totp_enabled = True
    await session.commit()

    if user.must_change_password:
        ticket = create_ticket("new_password", {"user_id": user.id})
        return NextStepResponse(ticket=ticket, method="new_password")
    return TokenResponse(access_token=create_access_token(user.id))


async def set_new_password(
    session: AsyncSession, ticket: str, new_password: str
) -> TokenResponse:
    """Bước 3, chỉ khi admin vừa cấp mật khẩu tạm: thành viên tự chọn mật khẩu."""
    data = read_ticket(ticket, "new_password")
    user = await session.get(User, data["user_id"]) if data else None
    if user is None or not user.must_change_password:
        raise InvalidTicketError
    if user.password_hash and verify_password(new_password, user.password_hash):
        raise SamePasswordError
    user.password_hash = hash_password(new_password)
    user.must_change_password = False
    await session.commit()
    return TokenResponse(access_token=create_access_token(user.id))
