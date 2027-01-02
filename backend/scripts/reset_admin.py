"""Cứu tài khoản admin khi chính admin quên mật khẩu hoặc mất điện thoại.

Chạy: python -m scripts.reset_admin admin@example.com
"""

import asyncio
import sys

from sqlalchemy import select

from app.core.database import SessionLocal, engine
from app.models import User
from app.services import user_service


async def main(email: str) -> None:
    async with SessionLocal() as session:
        user = await session.scalar(
            select(User).where(User.email == email.lower(), User.role == "admin")
        )
        if user is None:
            print(f"Không có admin nào dùng email: {email}")
        else:
            password = await user_service.reset_password(session, user.id)
            await user_service.reset_totp(session, user.id)
            print(f"Mật khẩu tạm của {email}: {password}")
            print("Lần đăng nhập tới sẽ hiện mã QR mới và yêu cầu đổi mật khẩu.")
    await engine.dispose()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Chạy: python -m scripts.reset_admin <email>")
    asyncio.run(main(sys.argv[1]))
