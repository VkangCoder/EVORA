from sqlalchemy import CheckConstraint, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Seat(Base):
    """Ghế thật trong khu, ví dụ hàng C số 5. Không có giá, không có trạng thái."""

    __tablename__ = "seats"
    __table_args__ = (
        UniqueConstraint("zone_id", "row_label", "number"),
        CheckConstraint("number > 0", name="number_positive"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    zone_id: Mapped[int] = mapped_column(ForeignKey("zones.id"))
    row_label: Mapped[str] = mapped_column(String(5))
    number: Mapped[int]
