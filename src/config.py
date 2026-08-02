import sys
from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

# pyrefly: ignore [missing-import]
sys.path.insert(0,str(Path(__file__).parent.parent))
from src.systems.dto import ClickHouseURL, RedisURL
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

    CLICK_HOUSE_PORT:int
    CLICK_HOUSE_HOST:str
    CLICK_HOUSE_USER:str
    CLICK_HOUSE_PASSWORD:str
    CLICK_HOUSE_DB_NAME:str
    ROOT_NAME:str
    ROOT_PASS:str
    ROOT_STATUS:str
    model_config = SettingsConfigDict(env_file=env_path/".env", extra="ignore")

    @property
    def DB(self) -> DatabaseSpec:
       parsing_url = db_parser(self)
       return parsing_url

    @property
    def CLICK_HOUSE_DB(self) -> ClickHouseURL:
        return ClickHouseURL(
            database=self.CLICK_HOUSE_DB_NAME,
            host=self.CLICK_HOUSE_HOST,
            port=self.CLICK_HOUSE_PORT,
            username=self.CLICK_HOUSE_USER,
            password=self.CLICK_HOUSE_PASSWORD,
        )
    @property
    def REDIS_URL(self) -> RedisURL:
        return RedisURL(
            port=self.REDIS_PORT,
            host=self.REDIS_HOST,
            link=f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}"
        )


settings = Settings() #type:ignore
settings.DB.url(mode=settings.DB.sync_mode)


if __name__ == '__main__':
    settings = Settings()