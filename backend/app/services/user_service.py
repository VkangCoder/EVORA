"""Việc admin làm với tài khoản CMS."""

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password, new_temporary_password
from app.models import Organizer, User


class DuplicateUserError(Exception):
    """Username hoặc email đã có người dùng."""


class InvalidOrganizerError(Exception):
    """manager và staff phải thuộc một ban tổ chức có thật, admin thì không."""


class NotCmsUserError(Exception):
    """Không tìm thấy tài khoản CMS này."""


async def list_users(session: AsyncSession) -> list[User]:
    result = await session.scalars(select(User).order_by(User.id))
    return list(result)


async def list_organizers(session: AsyncSession) -> list[Organizer]:
    result = await session.scalars(select(Organizer).order_by(Organizer.name))
    return list(result)


async def check_organizer(
    session: AsyncSession, role: str, organizer_id: int | None
) -> None:
    if role == "admin":
        if organizer_id is not None:
            raise InvalidOrganizerError
    elif organizer_id is None or await session.get(Organizer, organizer_id) is None:
        raise InvalidOrganizerError


async def get_cms_user(session: AsyncSession, user_id: int) -> User:
    user = await session.get(User, user_id)
    if user is None or user.role == "customer":
        raise NotCmsUserError
    return user


async def create_cms_user(
    session: AsyncSession,
    *,
    username: str,
    email: str,
    full_name: str,
    role: str,
    organizer_id: int | None,
) -> str:
    """Tạo tài khoản và trả về mật khẩu tạm để admin đưa cho thành viên."""
    await check_organizer(session, role, organizer_id)
    password = new_temporary_password()
    user = User(
        username=username,
        email=email.lower(),
        password_hash=hash_password(password),
        must_change_password=True,
        full_name=full_name,
        role=role,
        organizer_id=organizer_id,
    )
    session.add(user)
    try:
        await session.commit()
    except IntegrityError as error:
        await session.rollback()
        raise DuplicateUserError from error
    return password


async def change_role(
    session: AsyncSession, user_id: int, role: str, organizer_id: int | None
) -> User:
    user = await get_cms_user(session, user_id)
    await check_organizer(session, role, organizer_id)
    user.role = role
    user.organizer_id = organizer_id
    await session.commit()
    return user


async def reset_password(session: AsyncSession, user_id: int) -> str:
    """Thành viên quên mật khẩu: cấp mật khẩu tạm, họ phải đổi khi đăng nhập."""
    user = await get_cms_user(session, user_id)
    password = new_temporary_password()
    user.password_hash = hash_password(password)
    user.must_change_password = True
    await session.commit()
    return password


async def reset_totp(session: AsyncSession, user_id: int) -> User:
    """Thành viên mất điện thoại: xóa khóa cũ, lần đăng nhập sau quét QR lại."""
    user = await get_cms_user(session, user_id)
    user.totp_secret = None
    user.totp_enabled = False
    await session.commit()
    return user
