from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class TicketTier(Base):
    """Danh mục hạng vé: VIP, Standard, Economy... Không chứa giá."""

    __tablename__ = "ticket_tiers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)
    color: Mapped[str] = mapped_column(String(7))  # mã màu, ví dụ #F59E0B
    sort_order: Mapped[int] = mapped_column(server_default="0")
