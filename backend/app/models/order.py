
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Order(Base):
    """Đơn đặt vé của khách hàng."""

    __tablename__ = "orders"
    __table_args__ = (
        CheckConstraint("total_vnd >= 0", name="total_vnd_non_negative"),
        CheckConstraint(
            "status IN ('pending_payment', 'paid', 'expired', 'cancelled')",
            name="status",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(20), unique=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), index=True
    )
    event_id: Mapped[int] = mapped_column(
        ForeignKey("events.id"), index=True
    )
    total_vnd: Mapped[int] = mapped_column()
    status: Mapped[str] = mapped_column(
        String(20), server_default="pending_payment"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
