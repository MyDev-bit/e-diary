from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

from src.utils import DatabaseSpec, db_parser, db_types

env_path = Path(__file__).parent.parent





class Settings(BaseSettings):
    DB_PORT: int
    DB_HOST: str
    DB_USER: str
    DB_PASS: str
    DB_NAME: str
    MODE: Literal["TEST", "PROD"]
    REDIS_HOST: str
    REDIS_PORT: str
    ADMIN_SECRET_KEY: str
    ANALYSIS_SECRET_KEY: str
    SQLITE_DB_URL: str
    DB_TYPE: db_types

    model_config = SettingsConfigDict(env_file=env_path / ".env", extra="ignore")

    @property
    def DB(self) -> DatabaseSpec:
       parsing_url = db_parser(self)
       return parsing_url
    @property
    def REDIS_URL(self) -> str:
        return f"redis:://{self.REDIS_HOST}:{self.REDIS_PORT}"


settings = Settings()
settings.DB.url(mode=settings.DB.sync_mode)