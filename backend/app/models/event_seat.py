from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class EventSeat(Base):
    """Một ghế trong một sự kiện: hạng nào, còn trống hay đã bán."""

    __tablename__ = "event_seats"
    __table_args__ = (
        UniqueConstraint("event_id", "seat_id"),
        CheckConstraint(
            "status IN ('available', 'held', 'sold', 'blocked')", name="status"
        ),
        CheckConstraint(
            "status != 'held' OR held_until IS NOT NULL", name="held_has_expiry"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id"))
    seat_id: Mapped[int] = mapped_column(ForeignKey("seats.id"), index=True)
    event_tier_id: Mapped[int] = mapped_column(ForeignKey("event_tiers.id"), index=True)
    status: Mapped[str] = mapped_column(String(20), server_default="available")
    # Giờ hết hạn giữ ghế, chỉ có giá trị khi status là 'held'
    held_until: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    # Đơn nào đang giữ hoặc đã mua ghế
    held_by_order_id: Mapped[int | None] = mapped_column(
        ForeignKey("orders.id"), index=True
    )
