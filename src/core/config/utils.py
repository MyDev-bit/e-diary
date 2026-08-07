from dataclasses import dataclass
from enum import Enum


class db_types(Enum):
    sqlite = "sqlite"
    postgres = "postgres"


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
        return str(self.f.__url)


@dataclass
class DatabaseSpec:
    url: UrlSpec
    type: str
    sync_mode = "sync"
    async_mode = "async"


def db_parser(obj) -> DatabaseSpec:
    if obj.DB_TYPE.value == "sqlite":
        return DatabaseSpec(url=UrlSpec(obj.SQLITE_DB_URL, obj.DB_TYPE.value), type=obj.DB_TYPE)
    return DatabaseSpec(
        url=UrlSpec(
            f"postgresql+asyncpg://{obj.DB_USER}:{obj.DB_PASS}@{obj.DB_HOST}:{obj.DB_PORT}/{obj.DB_NAME}",
            type_db=obj.DB_TYPE.value,
        ),
        type=obj.DB_TYPE,
    )

