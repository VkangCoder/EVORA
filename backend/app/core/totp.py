"""Mã 6 số của Google Authenticator: đổi sau mỗi 30 giây, tính từ khóa bí mật."""

import pyotp


def new_secret() -> str:
    return pyotp.random_base32()


def build_uri(secret: str, email: str) -> str:
    """Nội dung của mã QR mà app Google Authenticator đọc được."""
    return pyotp.TOTP(secret).provisioning_uri(name=email, issuer_name="EVORA CMS")


def is_valid_code(secret: str, code: str) -> bool:
    # valid_window=1: nhận cả mã ngay trước và ngay sau, phòng khi đồng hồ lệch
    return pyotp.TOTP(secret).verify(code, valid_window=1)
