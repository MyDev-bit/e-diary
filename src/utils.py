from dataclasses import dataclass
from enum import Enum
from typing import TypeVar
from pydantic import BaseModel

SqliteType = TypeVar("SqliteType", bound=str)
PostgresType = TypeVar("PostgresType", bound=str)


class db_types(Enum):
    sqlite: SqliteType = "sqlite"
    postgres: PostgresType = "postgres"


class UrlSpec:
    def __init__(self, url, type_db) -> None:
        self.__url = url
        self.__type_db = type_db

    def __call__(self, mode: str) -> str:
        if mode == "async":
            if self.__type_db == "sqlite":
                return f"{self.__url}"
            return f"{self.__url}?async_fallback=True"
        return self.__url

    def __str__(self) -> str:
        return str(self.__url)

    def __repr__(self) -> str:
        return str(self.__url)


@dataclass
class DatabaseSpec:
    url: UrlSpec
    type: SqliteType | PostgresType
    sync_mode = "sync"
    async_mode = "async"


def db_parser(obj):
    if obj.DB_TYPE.value == "sqlite":
        return DatabaseSpec(url=UrlSpec(obj.SQLITE_DB_URL, obj.DB_TYPE.value), type=obj.DB_TYPE)
    return DatabaseSpec(
        url=UrlSpec(
            f"postgresql+asyncpg://{obj.DB_USER}:{obj.DB_PASS}@{obj.DB_HOST}:{obj.DB_PORT}/{obj.DB_NAME}",
            type_db=obj.DB_TYPE.value,
        ),
        type=obj.DB_TYPE,
    )

class ClickHouseURL(BaseModel):
    host: str | None = None
    username: str | None = None
    password: str | None = None
    port: int | None = None
    database:str | None = None