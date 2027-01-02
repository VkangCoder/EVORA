"""Đăng ký, kiểm tra mật khẩu, đổi mật khẩu."""

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import (
    create_ticket,
    hash_password,
    read_ticket,
    verify_password,
)
from app.models import User
from app.services import code_service


class EmailAlreadyUsedError(Exception):
    """Email đã có tài khoản."""


class AccountNotFoundError(Exception):
    """Không có tài khoản nào dùng email này."""


class ManagedByAdminError(Exception):
    """Tài khoản CMS không tự đặt lại mật khẩu, phải nhờ admin."""


class InvalidTicketError(Exception):
    """Vé tạm sai hoặc hết hạn, phải làm lại từ đầu."""


async def find_by_email(session: AsyncSession, email: str) -> User | None:
    return await session.scalar(select(User).where(User.email == email.lower()))


async def start_register(session: AsyncSession, email: str) -> None:
    """Bước 1: email chưa ai dùng thì gửi mã."""
    if await find_by_email(session, email) is not None:
        raise EmailAlreadyUsedError
    await code_service.send_code("register", email.lower())


async def verify_register(email: str, code: str) -> str:
    """Bước 2: đúng mã thì trả về vé chứng minh email này là của khách."""
    await code_service.check_code("register", email.lower(), code)
    return create_ticket("register", {"email": email.lower()})


async def finish_register(
    session: AsyncSession, ticket: str, password: str, full_name: str
) -> User:
    """Bước 3: có vé thì được đặt mật khẩu và tạo tài khoản."""
    data = read_ticket(ticket, "register")
    if data is None:
        raise InvalidTicketError

    user = User(
        email=data["email"],
        password_hash=hash_password(password),
        full_name=full_name,
        role="customer",
    )
    session.add(user)
    try:
        await session.commit()
    except IntegrityError as error:
        await session.rollback()
        raise EmailAlreadyUsedError from error
    return user


async def authenticate(
    session: AsyncSession, identifier: str, password: str
) -> User | None:
    """Khách dùng email, CMS dùng email hoặc username. Sai thì trả về None."""
    identifier = identifier.strip().lower()
    column = User.email if "@" in identifier else User.username
    user = await session.scalar(select(User).where(column == identifier))
    # password_hash trống: tài khoản chưa đặt mật khẩu
    if user is None or user.password_hash is None:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


async def send_password_code(session: AsyncSession, email: str) -> None:
    user = await find_by_email(session, email)
    if user is None:
        raise AccountNotFoundError
    if user.role != "customer":
        raise ManagedByAdminError
    await code_service.send_code("password", email.lower())


async def reset_password(
    session: AsyncSession, email: str, code: str, new_password: str
) -> None:
    await code_service.check_code("password", email.lower(), code)
    user = await find_by_email(session, email)
    if user is None:
        raise AccountNotFoundError
    if user.role != "customer":
        raise ManagedByAdminError
    user.password_hash = hash_password(new_password)
    await session.commit()
