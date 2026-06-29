import datetime

from pydantic import BaseModel, Field


class ResponseMessageDTO(BaseModel):
    message: str | list | None | dict[str, list] = Field(None)
    status: str | bool | None = Field(None)
    session_id: str | None = Field(None)
    data: list[dict] | dict | None = Field(None)
    time: datetime.datetime | None = Field(
        default_factory=lambda: datetime.datetime.now(tz=datetime.UTC),
    )
