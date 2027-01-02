"""Kiểm tra chuỗi credential Google gửi về, lấy ra thông tin tài khoản."""

from dataclasses import dataclass

from google.auth.exceptions import GoogleAuthError, TransportError
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token

from app.core.config import settings


class InvalidGoogleCredentialError(Exception):
    """Chuỗi credential sai, đã hết hạn, hoặc không phải của ứng dụng này."""


class GoogleUnavailableError(Exception):
    """Chưa khai google_client_id, hoặc không hỏi được khóa công khai của Google."""


@dataclass(frozen=True, slots=True)
class GoogleAccount:
    """Phần thông tin lấy từ credential, đã được Google xác nhận."""

    # Mã cố định của tài khoản Google, không đổi dù khách đổi email
    sub: str
    email: str
    full_name: str


def verify_credential(credential: str) -> GoogleAccount:
    """Chạy kiểu đồng bộ, nên gọi qua run_in_threadpool."""
    client_id = settings.google_client_id
    if not client_id:  # chưa cấu hình thì coi như nút Google đang tắt
        raise GoogleUnavailableError

    try:
        # Hàm này tự kiểm chữ ký, hạn dùng, nơi phát hành và đúng client_id
        claims = id_token.verify_oauth2_token(
            credential,
            google_requests.Request(),
            client_id,
            clock_skew_in_seconds=10,  # phòng khi đồng hồ máy chủ lệch vài giây
        )
    except TransportError as error:  # lỗi mạng, không gọi sang Google được
        raise GoogleUnavailableError from error
    except (GoogleAuthError, ValueError) as error:
        raise InvalidGoogleCredentialError from error

    # Google chỉ bảo đảm email là của khách khi email_verified bật
    if not claims.get("email") or not claims.get("email_verified"):
        raise InvalidGoogleCredentialError

    email: str = claims["email"].lower()
    return GoogleAccount(
        sub=claims["sub"],
        email=email,
        # Cột full_name không được trống, thiếu tên thì lấy phần trước dấu @
        full_name=claims.get("name") or email.split("@")[0],
    )
