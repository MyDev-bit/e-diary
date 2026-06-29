from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Literal, TypeVar

from pydantic_settings import BaseSettings, SettingsConfigDict

env_path = Path(__file__).parent.parent

SqliteType = TypeVar("SqliteType",bound=str)
PostgresType = TypeVar("PostgresType",bound=str)




class db_types(Enum):
    sqlite:SqliteType = "sqlite"
    postgres:PostgresType = "postgres"



class UrlSpec:

    def __init__(self,url,type_db):
        self.__url = url
        self.__type_db = type_db

    def __call__(self, mode:str) -> str:
        if mode == "async":
            if self.__type_db == "sqlite":
                return f"{self.__url}"
            return f"{self.__url}?async_fallback=True"
        return self.__url

    def __str__(self):
        return self.__url




@dataclass
class DatabaseSpec:
    url:UrlSpec
    type:SqliteType | PostgresType
    sync_mode = "sync"
    async_mode = "async"




def db_parser(obj):
    if obj.DB_TYPE.value == "sqlite":
        return DatabaseSpec(url=UrlSpec(obj.SQLITE_DB_URL,obj.DB_TYPE.value),type=obj.DB_TYPE)
    return DatabaseSpec(url=UrlSpec(f"postgresql+asyncpg://{obj.DB_USER}:{obj.DB_PASS}@{obj.DB_HOST}:{obj.DB_PORT}/{obj.DB_NAME}",
                                    type_db=obj.DB_TYPE.value),
                        type=obj.DB_TYPE)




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
    def REDIS_URL(self):
        return f"redis:://{self.REDIS_HOST}:{self.REDIS_PORT}"


settings = Settings()
settings.DB.url(mode=settings.DB.sync_mode)