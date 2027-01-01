from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class User(Base):
    """Tài khoản đăng nhập, dùng chung cho web khách và CMS."""

    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint(
            "role IN ('admin', 'manager', 'staff', 'customer')", name="role"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    # Email dành cho khách hàng
    email: Mapped[str] = mapped_column(String(255), unique=True)

    # CMS có username, khách đăng nhập bằng email
    username: Mapped[str | None] = mapped_column(String(50), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str] = mapped_column(String(200))
    role: Mapped[str] = mapped_column(String(20), server_default="customer")
    # manager và staff thuộc một ban tổ chức; admin và khách thì để trống
    organizer_id: Mapped[int | None] = mapped_column(
        ForeignKey("organizers.id"), index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
