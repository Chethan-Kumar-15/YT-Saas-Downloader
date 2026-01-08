from pydantic import BaseSettings


class Settings(BaseSettings):
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000
    REDIS_URL: str = "redis://localhost:6379"
    DATABASE_URL: str = "postgresql://localhost:5432/youtube_downloader"
    RATE_LIMIT_REQUESTS: int = 10
    RATE_LIMIT_WINDOW: int = 60
    SECRET_KEY: str = "REPLACE_ME"

    class Config:
        env_file = ".env"


settings = Settings()