from sqlalchemy import func, insert, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Seat, Venue, Zone
from app.schemas.venue import (
    VenueCreate,
    VenueDetail,
    VenueListItem,
    ZoneCreate,
    ZoneOut,
)


class VenueNotFoundError(Exception):
    """Không có địa điểm, hoặc địa điểm của ban tổ chức khác."""


class ZoneNameTakenError(Exception):
    """Địa điểm đã có khu trùng tên."""


class RowOutOfRangeError(Exception):
    """Hàng cuối vượt quá Z."""


def build_row_labels(first_row: str, row_count: int) -> list[str]:
    """Từ hàng A, 3 hàng ra ["A", "B", "C"]."""
    first = ord(first_row)
    if first + row_count - 1 > ord("Z"):
        raise RowOutOfRangeError
    return [chr(first + i) for i in range(row_count)]


async def list_venues(session: AsyncSession, organizer_id: int) -> list[VenueListItem]:
    rows = await session.execute(
        select(
            Venue.id,
            Venue.name,
            Venue.city,
            Venue.address,
            # Nối thêm seats làm mỗi khu lặp lại nhiều dòng, nên phải đếm distinct
            func.count(Zone.id.distinct()).label("zone_count"),
            func.count(Seat.id).label("seat_count"),
        )
        .outerjoin(Zone, Zone.venue_id == Venue.id)
        .outerjoin(Seat, Seat.zone_id == Zone.id)
        .where(Venue.organizer_id == organizer_id)
        .group_by(Venue.id)
        .order_by(Venue.id)
    )
    return [VenueListItem.model_validate(row) for row in rows]


async def create_venue(
    session: AsyncSession, organizer_id: int, data: VenueCreate
) -> Venue:
    venue = Venue(
        organizer_id=organizer_id,
        name=data.name,
        city=data.city,
        address=data.address,
    )
    session.add(venue)
    await session.commit()
    return venue


async def _get_own_venue(
    session: AsyncSession, organizer_id: int, venue_id: int
) -> Venue:
    venue = await session.scalar(
        select(Venue).where(Venue.id == venue_id, Venue.organizer_id == organizer_id)
    )
    if venue is None:
        raise VenueNotFoundError
    return venue


async def get_venue_detail(
    session: AsyncSession, organizer_id: int, venue_id: int
) -> VenueDetail:
    venue = await _get_own_venue(session, organizer_id, venue_id)
    zones = await session.execute(
        select(
            Zone.id,
            Zone.name,
            Zone.sort_order,
            func.count(Seat.id).label("seat_count"),
        )
        .outerjoin(Seat, Seat.zone_id == Zone.id)
        .where(Zone.venue_id == venue.id)
        .group_by(Zone.id)
        .order_by(Zone.sort_order, Zone.id)
    )
    return VenueDetail(
        id=venue.id,
        name=venue.name,
        city=venue.city,
        address=venue.address,
        zones=[ZoneOut.model_validate(zone) for zone in zones],
    )


async def create_zone(
    session: AsyncSession, organizer_id: int, venue_id: int, data: ZoneCreate
) -> ZoneOut:
    """Tạo khu và toàn bộ ghế trong một transaction: lỗi thì không lưu gì cả."""
    venue = await _get_own_venue(session, organizer_id, venue_id)
    row_labels = build_row_labels(data.first_row, data.row_count)

    zone = Zone(venue_id=venue.id, name=data.name, sort_order=data.sort_order)
    session.add(zone)
    try:
        # Gửi INSERT ngay để có zone.id. Trùng tên thì database báo lỗi ở đây,
        # nên hai người tạo cùng lúc vẫn chỉ một người thành công.
        await session.flush()
    except IntegrityError as error:
        await session.rollback()
        raise ZoneNameTakenError from error

    seats = [
        {"zone_id": zone.id, "row_label": row_label, "number": number}
        for row_label in row_labels
        for number in range(1, data.seats_per_row + 1)
    ]
    await session.execute(insert(Seat), seats)
    await session.commit()
    return ZoneOut(
        id=zone.id,
        name=zone.name,
        sort_order=zone.sort_order,
        seat_count=len(seats),
    )
