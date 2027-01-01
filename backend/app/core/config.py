from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str
    redis_url: str

    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_SECURE: bool = False
    SMTP_USER: str
    SMTP_PASSWORD: str
    MAIL_FROM_NAME: str
    MAIL_FROM_ADDRESS: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
