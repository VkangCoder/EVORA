from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, false, func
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
    email: Mapped[str] = mapped_column(String(255), unique=True)

    # Chỉ tài khoản CMS có. CMS đăng nhập bằng email hoặc username đều được
    username: Mapped[str | None] = mapped_column(String(50), unique=True)
    # Trống: khách đăng ký bằng Google, chưa đặt mật khẩu
    password_hash: Mapped[str | None] = mapped_column(String(255))
    # Mã cố định của tài khoản Google (trường "sub"), không đổi dù khách đổi email
    google_sub: Mapped[str | None] = mapped_column(String(255), unique=True)
    # true: đang dùng mật khẩu tạm admin cấp, lần đăng nhập tới phải đổi
    must_change_password: Mapped[bool] = mapped_column(server_default=false())
    # Khóa của Google Authenticator, chỉ tài khoản CMS có
    totp_secret: Mapped[str | None] = mapped_column(String(32))
    # true: đã quét QR và nhập đúng mã lần đầu
    totp_enabled: Mapped[bool] = mapped_column(server_default=false())
    full_name: Mapped[str] = mapped_column(String(200))
    role: Mapped[str] = mapped_column(String(20), server_default="customer")
    # manager và staff thuộc một ban tổ chức; admin và khách thì để trống
    organizer_id: Mapped[int | None] = mapped_column(
        ForeignKey("organizers.id"), index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
