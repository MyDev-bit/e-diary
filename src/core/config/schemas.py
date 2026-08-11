from pydantic import BaseModel


class RedisURL(BaseModel):
    host: str
    port: int
    link:str

class ClickHouseURL(BaseModel):
    host: str | None = None
    username: str | None = None
    password: str | None = None
    port: int | None = None
    database:str | None = None
