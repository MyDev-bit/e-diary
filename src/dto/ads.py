from pydantic import BaseModel
from pydantic_settings import SettingsConfigDict


class AdsEntity(BaseModel):
    ad_text: str
    ad_author_id: str
    ad_class_id: str
    ad_uuid: str


class AdNewsDTO(BaseModel):
    ad_text: str

    model_config = SettingsConfigDict(from_attributes=True)


class AdResponseDTO(AdNewsDTO):
    ad_author_id: str
    ad_uuid: str
