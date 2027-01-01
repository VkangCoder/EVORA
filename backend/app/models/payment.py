
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Payment(Base):
    """Thông tin xác nhận thanh toán đơn hàng."""

    __tablename__ = "payments"
    __table_args__ = (
        CheckConstraint(
            "amount_vnd >= 0", name="amount_vnd_non_negative"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id"), unique=True
    )
    amount_vnd: Mapped[int] = mapped_column()
    confirmed_by: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )
    confirmed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    note: Mapped[str | None] = mapped_column(
        String(500), nullable=True
    )
