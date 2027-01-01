from typing import Literal

# Mã thành phố lưu trong venues.city. Thêm thành phố thì sửa ở đây
# và ở frontend/src/constants/cities.ts
CityCode = Literal["hcm", "da-nang", "nha-trang"]

CITY_NAMES: dict[CityCode, str] = {
    "hcm": "TP.HCM",
    "da-nang": "Đà Nẵng",
    "nha-trang": "Nha Trang",
}
