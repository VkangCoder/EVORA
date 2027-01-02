"""Mã xác thực 6 số gửi qua email. Lưu trong Redis vì Redis tự xóa khi hết hạn."""

import hashlib
import hmac
import secrets

from fastapi.concurrency import run_in_threadpool

from app.core.config import settings
from app.core.database import redis_client
from app.core.email_template import code_email
from app.core.mail import MailError, send_mail

CODE_SECONDS = 10 * 60
RESEND_SECONDS = 60
MAX_TRIES = 5
MAX_SENDS_PER_HOUR = 10

SUBJECTS = {
    "register": "Mã đăng ký tài khoản EVORA",
    "login": "Mã đăng nhập EVORA",
    "password": "Mã đặt lại mật khẩu EVORA",
}


class CodeSentTooOftenError(Exception):
    """Vừa gửi mã xong, hoặc đã gửi quá nhiều lần trong một giờ."""


class InvalidCodeError(Exception):
    """Mã sai, hết hạn, đã dùng, hoặc đã nhập sai quá nhiều lần."""


def hash_code(code: str) -> bytes:
    """Không lưu mã thật, để ai đọc được Redis cũng không biết mã."""
    key = settings.jwt_secret.encode()
    return hmac.new(key, code.encode(), hashlib.sha256).hexdigest().encode()


async def count_up(key: str, seconds: int) -> int:
    """Đếm thêm 1. Bộ đếm tự xóa sau số giây cho trước."""
    count = await redis_client.incr(key)
    await redis_client.expire(key, seconds, nx=True)
    return count


async def send_code(purpose: str, email: str) -> None:
    name = f"{purpose}:{email}"
    if not await redis_client.set(f"code_wait:{name}", 1, nx=True, ex=RESEND_SECONDS):
        # Vừa gửi chưa đầy 1 phút: mã cũ còn dùng được thì cho nhập mã đó
        if await redis_client.exists(f"code:{name}"):
            return
        raise CodeSentTooOftenError
    if await count_up(f"code_sends:{name}", 3600) > MAX_SENDS_PER_HOUR:
        raise CodeSentTooOftenError

    code = f"{secrets.randbelow(1_000_000):06d}"
    await redis_client.set(f"code:{name}", hash_code(code), ex=CODE_SECONDS)
    await redis_client.delete(f"code_tries:{name}")

    minutes = CODE_SECONDS // 60
    body = (
        f"Mã xác thực của bạn là: {code}\n\n"
        f"Mã dùng được trong {minutes} phút. Đừng đưa mã này cho ai.\n"
        "Nếu bạn không yêu cầu, hãy bỏ qua email này."
    )
    html = code_email(code, minutes)
    try:
        # Gửi mail mất vài giây, đưa sang luồng riêng để không chặn request khác
        await run_in_threadpool(send_mail, email, SUBJECTS[purpose], body, html)
    except MailError:
        # Chưa gửi được thì cho bấm gửi lại ngay
        await redis_client.delete(f"code:{name}", f"code_wait:{name}")
        raise


async def check_code(purpose: str, email: str, code: str) -> None:
    """Mã đúng thì xóa luôn để không dùng lại được. Mã sai thì báo lỗi."""
    name = f"{purpose}:{email}"
    saved = await redis_client.get(f"code:{name}")
    if saved is None:
        raise InvalidCodeError
    if await count_up(f"code_tries:{name}", CODE_SECONDS) > MAX_TRIES:
        await redis_client.delete(f"code:{name}")
        raise InvalidCodeError
    if not hmac.compare_digest(saved, hash_code(code)):
        raise InvalidCodeError
    # Hai request cùng gửi một mã: chỉ request xóa được mã là thành công
    if not await redis_client.delete(f"code:{name}"):
        raise InvalidCodeError
    await redis_client.delete(f"code_wait:{name}")
