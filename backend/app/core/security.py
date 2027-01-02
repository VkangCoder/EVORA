import secrets
from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash

from app.core.config import settings

ALGORITHM = "HS256"
password_hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def new_temporary_password() -> str:
    """Mật khẩu tạm 10 ký tự, bỏ các ký tự dễ đọc nhầm như 0 và o, 1 và l."""
    return "".join(secrets.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(10))


def verify_password(password: str, password_hash: str) -> bool:
    return password_hasher.verify(password, password_hash)


def create_access_token(user_id: int) -> str:
    expires_at = datetime.now(UTC) + timedelta(minutes=settings.access_token_minutes)
    payload = {"sub": str(user_id), "exp": expires_at}
    return jwt.encode(payload, settings.jwt_secret, algorithm=ALGORITHM)


def read_access_token(token: str) -> int | None:
    """Trả về id người dùng, hoặc None nếu token sai hay hết hạn."""
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[ALGORITHM])
        return int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        return None


def create_ticket(purpose: str, data: dict, minutes: int = 15) -> str:
    """Vé tạm giữa hai bước, ví dụ đã đúng mật khẩu nhưng chưa nhập mã."""
    expires_at = datetime.now(UTC) + timedelta(minutes=minutes)
    payload = {"purpose": purpose, "data": data, "exp": expires_at}
    return jwt.encode(payload, settings.jwt_secret, algorithm=ALGORITHM)


def read_ticket(ticket: str, purpose: str) -> dict | None:
    """Trả về dữ liệu trong vé, hoặc None nếu vé sai, hết hạn hay sai mục đích."""
    try:
        payload = jwt.decode(ticket, settings.jwt_secret, algorithms=[ALGORITHM])
    except jwt.InvalidTokenError:
        return None
    return payload["data"] if payload.get("purpose") == purpose else None
