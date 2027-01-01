from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Venue(Base):
    """Địa điểm, dùng lại được cho nhiều sự kiện."""

    __tablename__ = "venues"

    id: Mapped[int] = mapped_column(primary_key=True)
    organizer_id: Mapped[int] = mapped_column(ForeignKey("organizers.id"), index=True)
    name: Mapped[str] = mapped_column(String(200))
    city: Mapped[str] = mapped_column(String(30), index=True, server_default="hcm")
    address: Mapped[str] = mapped_column(String(500))
