from functools import lru_cache
import os

from pydantic import BaseModel, Field


class Settings(BaseModel):
    service_name: str = Field(default="ai-portfolio-backend")
    upstream_timeout_seconds: float = Field(default=2.0, gt=0)
    max_retries: int = Field(default=2, ge=0, le=5)


@lru_cache
def get_settings() -> Settings:
    return Settings(
        service_name=os.getenv("SERVICE_NAME", "ai-portfolio-backend"),
        upstream_timeout_seconds=float(os.getenv("UPSTREAM_TIMEOUT_SECONDS", "2.0")),
        max_retries=int(os.getenv("MAX_RETRIES", "2")),
    )

