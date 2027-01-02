from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmailRequest(BaseModel):
    email: EmailStr = Field(max_length=255)


class EmailCodeRequest(EmailRequest):
    code: str = Field(pattern=r"^\d{6}$")


class TicketRequest(BaseModel):
    ticket: str


class RegisterRequest(TicketRequest):
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=1, max_length=200)


class VerifyLoginRequest(TicketRequest):
    code: str = Field(pattern=r"^\d{6}$")


class NewPasswordRequest(TicketRequest):
    new_password: str = Field(min_length=8, max_length=128)


class ResetPasswordRequest(EmailCodeRequest):
    new_password: str = Field(min_length=8, max_length=128)


class GoogleLoginRequest(BaseModel):
    # Chuỗi Google trả về cho web sau khi khách chọn tài khoản
    credential: str = Field(min_length=1, max_length=4096)


class UserResponse(BaseModel):
    # Cho phép tạo từ model User của SQLAlchemy
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    username: str | None
    full_name: str
    role: str
    organizer_id: int | None
    totp_enabled: bool


class TicketResponse(BaseModel):
    ticket: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class NextStepResponse(BaseModel):
    """Còn một bước nữa mới nhận được token."""

    ticket: str
    # email: mã vừa gửi vào hộp thư
    # app: xem mã trong Google Authenticator
    # app_setup: lần đầu, phải quét mã QR trước
    # new_password: đang dùng mật khẩu tạm, phải đặt mật khẩu mới
    method: Literal["email", "app", "app_setup", "new_password"]


class TotpSetupResponse(BaseModel):
    secret: str
    uri: str
