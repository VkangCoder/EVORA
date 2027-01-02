from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path

from app.api.deps import SessionDep, require_role
from app.models import User
from app.schemas.venue import (
    VenueCreate,
    VenueDetail,
    VenueListItem,
    VenueOut,
    ZoneCreate,
    ZoneOut,
)
from app.services import venue_service

router = APIRouter(prefix="/manage/venues", tags=["venues"])

ManagerDep = Annotated[User, Depends(require_role("manager"))]
# id trong database là int 4 byte, số lớn hơn thì chắc chắn không có
VenueId = Annotated[int, Path(ge=1, le=2_147_483_647)]


@router.get("")
async def list_venues(session: SessionDep, manager: ManagerDep) -> list[VenueListItem]:
    return await venue_service.list_venues(session, manager.organizer_id)


@router.post("", status_code=201, response_model=VenueOut)
async def create_venue(data: VenueCreate, session: SessionDep, manager: ManagerDep):
    return await venue_service.create_venue(session, manager.organizer_id, data)


@router.get("/{venue_id}")
async def get_venue(
    venue_id: VenueId, session: SessionDep, manager: ManagerDep
) -> VenueDetail:
    try:
        return await venue_service.get_venue_detail(
            session, manager.organizer_id, venue_id
        )
    except venue_service.VenueNotFoundError as error:
        raise HTTPException(404, "Không tìm thấy địa điểm") from error


@router.post("/{venue_id}/zones", status_code=201)
async def create_zone(
    venue_id: VenueId, data: ZoneCreate, session: SessionDep, manager: ManagerDep
) -> ZoneOut:
    try:
        return await venue_service.create_zone(
            session, manager.organizer_id, venue_id, data
        )
    except venue_service.VenueNotFoundError as error:
        raise HTTPException(404, "Không tìm thấy địa điểm") from error
    except venue_service.ZoneNameTakenError as error:
        raise HTTPException(409, "Địa điểm này đã có khu trùng tên") from error
    except venue_service.RowOutOfRangeError as error:
        raise HTTPException(422, "Số hàng vượt quá hàng Z") from error
