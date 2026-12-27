from sqlalchemy import CheckConstraint, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Zone(Base):
    """Khu trong địa điểm: Floor, Balcony, Lounge..."""

    __tablename__ = "zones"
    __table_args__ = (
        UniqueConstraint("venue_id", "name"),
        CheckConstraint(
            "admission_type IN ('seated', 'standing')", name="admission_type"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    venue_id: Mapped[int] = mapped_column(ForeignKey("venues.id"))
    name: Mapped[str] = mapped_column(String(100))
    # Bản này chỉ dùng 'seated'; 'standing' để dành cho khu đứng sau này
    admission_type: Mapped[str] = mapped_column(String(20), server_default="seated")
    sort_order: Mapped[int] = mapped_column(server_default="0")
