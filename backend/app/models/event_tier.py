from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class EventTier(Base):
    """Giá của một hạng vé trong một sự kiện."""

    __tablename__ = "event_tiers"
    __table_args__ = (
        UniqueConstraint("event_id", "ticket_tier_id"),
        CheckConstraint("price_vnd >= 0", name="price_not_negative"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id"))
    ticket_tier_id: Mapped[int] = mapped_column(ForeignKey("ticket_tiers.id"))
    price_vnd: Mapped[int]
