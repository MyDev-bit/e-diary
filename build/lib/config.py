from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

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
    DB_TYPE: Literal["sqlite", "postgres"]

    model_config = SettingsConfigDict(env_file=env_path / ".env",
                                      extra="ignore")

    @property
    def DB_URL(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    @property
    def REDIS_URL(self):
        return f"redis:://{self.REDIS_HOST}:{self.REDIS_PORT}"


settings = Settings()
