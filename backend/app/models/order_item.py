
from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class OrderItem(Base):
    """Chi tiết ghế được đặt trong một đơn hàng."""

    __tablename__ = "order_items"
    __table_args__ = (
        UniqueConstraint("order_id", "event_seat_id"),
        CheckConstraint(
            "price_vnd >= 0", name="price_vnd_non_negative"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id")
    )
    event_seat_id: Mapped[int] = mapped_column(
        ForeignKey("event_seats.id"), index=True
    )
    price_vnd: Mapped[int] = mapped_column()
