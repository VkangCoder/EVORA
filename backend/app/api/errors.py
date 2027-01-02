"""Đổi lỗi nghiệp vụ thành mã HTTP, để các controller không phải try/except."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.google import GoogleUnavailableError, InvalidGoogleCredentialError
from app.core.mail import MailError
from app.services.auth_service import (
    AccountNotFoundError,
    EmailAlreadyUsedError,
    InvalidTicketError,
    ManagedByAdminError,
)
from app.services.code_service import CodeSentTooOftenError, InvalidCodeError
from app.services.login_service import GoogleNotAllowedError, SamePasswordError

ERRORS: dict[type[Exception], tuple[int, str]] = {
    InvalidCodeError: (400, "Mã không đúng hoặc đã hết hạn"),
    InvalidTicketError: (400, "Đã quá thời gian, vui lòng làm lại từ đầu"),
    SamePasswordError: (400, "Mật khẩu mới phải khác mật khẩu tạm"),
    InvalidGoogleCredentialError: (401, "Google không xác nhận được tài khoản này"),
    ManagedByAdminError: (403, "Tài khoản CMS: hãy báo admin cấp lại mật khẩu"),
    AccountNotFoundError: (404, "Email này chưa có tài khoản"),
    EmailAlreadyUsedError: (409, "Email đã được sử dụng"),
    GoogleNotAllowedError: (409, "Email này không đăng nhập bằng Google được"),
    CodeSentTooOftenError: (429, "Vừa gửi mã rồi, vui lòng đợi một chút"),
    GoogleUnavailableError: (503, "Đăng nhập Google đang không dùng được"),
    MailError: (503, "Chưa gửi được email, vui lòng thử lại"),
}


def add_error_handlers(app: FastAPI) -> None:
    async def handle(_: Request, error: Exception) -> JSONResponse:
        status_code, message = ERRORS[type(error)]
        return JSONResponse({"detail": message}, status_code=status_code)

    for error_type in ERRORS:
        app.add_exception_handler(error_type, handle)
