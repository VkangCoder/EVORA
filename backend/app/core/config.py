from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # extra="ignore": .env có biến lạ thì bỏ qua, không báo lỗi
    # env_ignore_empty=True: biến để trống trong .env thì dùng giá trị mặc định
    model_config = SettingsConfigDict(
        env_file=".env", extra="ignore", env_ignore_empty=True
    )

    database_url: str
    redis_url: str
    jwt_secret: str

    # thời gian sống của access token (480 phút = 8 giờ)
    access_token_minutes: int = 480

    # SMTP_HOST: str
    # SMTP_PORT: int
    # SMTP_SECURE: bool = False
    # SMTP_USER: str
    # SMTP_PASSWORD: str
    # MAIL_FROM_NAME: str
    # MAIL_FROM_ADDRESS: str

    # false: đăng nhập không hỏi mã. Chỉ dùng lúc thử API trên máy mình
    login_code_required: bool = False

    # Đăng nhập Google: để trống thì nút Google không dùng được
    google_client_id: str | None = None

    # Gửi email: chưa dùng, nên để trống trong .env vẫn chạy được
    SMTP_HOST: str | None = None
    SMTP_PORT: int = 587
    SMTP_SECURE: bool = False
    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None
    MAIL_FROM_NAME: str = "EVORA"
    MAIL_FROM_ADDRESS: str | None = None


settings = Settings()
