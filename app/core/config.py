from functools import lru_cache
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="SecOps Backend", alias="APP_NAME")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    # Timeouts / retries
    request_timeout: float = Field(default=15.0, alias="REQUEST_TIMEOUT")
    max_retries: int = Field(default=3, alias="MAX_RETRIES")

    # Trend Vision One
    tvo_base_url: Optional[str] = Field(default=None, alias="TVO_BASE_URL")
    tvo_api_key: Optional[str] = Field(default=None, alias="TVO_API_KEY")

    # Qualys
    qualys_base_url: Optional[str] = Field(default=None, alias="QUALYS_BASE_URL")
    qualys_username: Optional[str] = Field(default=None, alias="QUALYS_USERNAME")
    qualys_password: Optional[str] = Field(default=None, alias="QUALYS_PASSWORD")

    model_config = SettingsConfigDict(env_file=".env", env_prefix="")


@lru_cache()
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]

