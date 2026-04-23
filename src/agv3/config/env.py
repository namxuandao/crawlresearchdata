from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    node_env: str = Field(default="development", alias="NODE_ENV")
    port: int = Field(default=3000, alias="PORT")
    run_default_mode: str = Field(default="AUTO_FULL", alias="RUN_DEFAULT_MODE")
    run_default_scope: str = Field(default="DELTA", alias="RUN_DEFAULT_SCOPE")
    log_level: str = Field(default="info", alias="LOG_LEVEL")


settings = AppSettings()
