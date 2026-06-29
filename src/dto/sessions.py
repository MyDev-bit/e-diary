from pydantic import BaseModel
from pydantic_settings import SettingsConfigDict


class SessionEntity(BaseModel):
    session_id: str
    user_id: str
    user_name: str

    model_config = SettingsConfigDict(from_attributes=True)
