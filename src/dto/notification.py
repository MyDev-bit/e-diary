from pydantic import BaseModel
from pydantic_settings import SettingsConfigDict


class NotificationsEntity(BaseModel):
    notification_text: str
    notification_uuid: str
    notification_user_uuid: str

    model_config = SettingsConfigDict(from_attributes=True)
