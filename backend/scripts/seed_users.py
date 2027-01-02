"""Tạo tài khoản mẫu cho mỗi vai trò. Chạy lại nhiều lần không bị trùng."""

import asyncio

from sqlalchemy import select

from app.core.database import SessionLocal, engine
from app.core.security import hash_password
from app.models import Organizer, User

PASSWORD = "evora123"  # chỉ dùng trên máy dev
ORGANIZER_NAME = "Ban tổ chức mẫu"
ACCOUNTS = [
    # email, username, họ tên, vai trò
    ("admin@example.com", "admin", "Admin mẫu", "admin"),
    ("manager@example.com", "manager", "Manager mẫu", "manager"),
    ("staff@example.com", "staff", "Staff mẫu", "staff"),
    ("customer@example.com", None, "Khách mẫu", "customer"),
    ("customer2@example.com", None, "Khách mẫu 2", "customer"),
]


async def main() -> None:
    async with SessionLocal() as session:
        organizer = await session.scalar(
            select(Organizer).where(Organizer.name == ORGANIZER_NAME)
        )
        if organizer is None:
            organizer = Organizer(name=ORGANIZER_NAME, status="approved")
            session.add(organizer)
            await session.flush()  # để organizer có id ngay

        for email, username, full_name, role in ACCOUNTS:
            user = await session.scalar(select(User).where(User.email == email))
            if user is not None:
                user.username = username  # bổ sung cho tài khoản tạo từ bản cũ
                print(f"Đã có: {email}")
                continue
            in_organizer = role in ("manager", "staff")
            session.add(
                User(
                    email=email,
                    username=username,
                    password_hash=hash_password(PASSWORD),
                    full_name=full_name,
                    role=role,
                    organizer_id=organizer.id if in_organizer else None,
                )
            )
            print(f"Đã tạo: {email}")

        await session.commit()
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
