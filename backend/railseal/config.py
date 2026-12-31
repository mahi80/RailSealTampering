import os
from functools import lru_cache

from pydantic import BaseModel, Field


class Settings(BaseModel):
    app_env: str = "development"
    max_upload_mb: int = Field(default=12, ge=1, le=50)
    model_path: str | None = None
    database_path: str = "./railseal_dev.sqlite3"
    ocr_enabled: bool = False
    cors_origins: list[str] = ["http://localhost:3000"]


@lru_cache
def get_settings() -> Settings:
    origins = os.getenv("CORS_ORIGINS", "http://localhost:3000")
    return Settings(
        app_env=os.getenv("APP_ENV", "development"),
        max_upload_mb=int(os.getenv("MAX_UPLOAD_MB", "12")),
        model_path=os.getenv("MODEL_PATH") or None,
        database_path=os.getenv("DATABASE_PATH", "./railseal_dev.sqlite3"),
        ocr_enabled=os.getenv("OCR_ENABLED", "false").lower() == "true",
        cors_origins=[item.strip() for item in origins.split(",") if item.strip()],
    )
