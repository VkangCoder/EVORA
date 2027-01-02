import smtplib
import ssl
from email.message import EmailMessage
from email.utils import formataddr

from app.core.config import settings


class MailError(Exception):
    """Không gửi được email."""


def send_mail(to: str, subject: str, body: str, html: str | None = None) -> None:
    """Gửi email. Chưa cấu hình SMTP thì in ra terminal.

    body là bản chữ thường, luôn phải có. html là bản đẹp, để thêm cũng được:
    ứng dụng mail nào đọc được HTML thì hiện bản đẹp, không thì hiện bản chữ.
    """
    host, user, password = (
        settings.SMTP_HOST,
        settings.SMTP_USER,
        settings.SMTP_PASSWORD,
    )
    is_sample_account = to.endswith("@example.com")  # hộp thư không có thật
    if not host or not user or not password or is_sample_account:
        print(f"\n--- EMAIL gửi {to} ---\n{subject}\n\n{body}\n---\n", flush=True)
        return

    message = EmailMessage()
    sender = settings.MAIL_FROM_ADDRESS or user
    message["From"] = formataddr((settings.MAIL_FROM_NAME, sender))
    message["To"] = to
    message["Subject"] = subject
    message.set_content(body)
    if html:
        # Gắn thêm bản HTML vào cùng một thư, ứng dụng mail tự chọn bản hợp nhất
        message.add_alternative(html, subtype="html")

    context = ssl.create_default_context()
    try:
        if settings.SMTP_SECURE:  # cổng 465: mã hóa ngay từ đầu
            server = smtplib.SMTP_SSL(
                host, settings.SMTP_PORT, timeout=8, context=context
            )
        else:  # cổng 587: kết nối xong mới chuyển sang mã hóa
            server = smtplib.SMTP(host, settings.SMTP_PORT, timeout=8)
        with server:
            if not settings.SMTP_SECURE:
                server.starttls(context=context)
            server.login(user, password)
            server.send_message(message)
    except (OSError, smtplib.SMTPException) as error:
        raise MailError from error
