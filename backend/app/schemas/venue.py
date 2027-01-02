from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

from app.core.cities import CityCode

# Bỏ khoảng trắng hai đầu, nên chuỗi toàn dấu cách cũng bị coi là bỏ trống
Name = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)
]
Address = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)
]
ZoneName = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)
]


class VenueCreate(BaseModel):
    name: Name
    city: CityCode
    address: Address


class VenueOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    city: str
    address: str


class VenueListItem(VenueOut):
    zone_count: int
    seat_count: int


class ZoneCreate(BaseModel):
    name: ZoneName
    first_row: str = Field(pattern=r"^[A-Z]$")
    row_count: int = Field(ge=1, le=26)
    seats_per_row: int = Field(ge=1, le=100)
    sort_order: int = Field(default=0, ge=0, le=1000)


class ZoneOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    sort_order: int
    seat_count: int


class VenueDetail(VenueOut):
    zones: list[ZoneOut]
