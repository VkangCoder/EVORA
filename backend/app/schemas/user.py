from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

CmsRole = Literal["admin", "manager", "staff"]


class CreateCmsUserRequest(BaseModel):
    # Chữ thường, số, dấu chấm, gạch ngang, gạch dưới. Không có "@" nên
    # không bao giờ lẫn với email
    username: str = Field(min_length=3, max_length=50, pattern=r"^[a-z0-9._-]+$")
    email: EmailStr = Field(max_length=255)
    full_name: str = Field(min_length=1, max_length=200)
    role: CmsRole
    organizer_id: int | None = None


class ChangeRoleRequest(BaseModel):
    role: CmsRole
    organizer_id: int | None = None


class TemporaryPasswordResponse(BaseModel):
    """Chỉ trả về đúng một lần. Database chỉ lưu bản đã băm."""

    temporary_password: str


class OrganizerOption(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
