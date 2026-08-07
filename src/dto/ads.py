from typing import TypeVar

from pydantic import BaseModel, Field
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

_T = TypeVar("_T")


class AdsChecker(BaseModel):

    school_id:str | None = Field(None)

class AdsAddChecker(AdsChecker):
    class_id:str | None = Field(None)
    user_id:str | None = Field(None)

    # pyrefly: ignore [invalid-type-var]
    filter_roles_list:_T

    model_config = SettingsConfigDict(from_attributes=True,extra="ignore")

class AdsGetChecker(BaseModel):
    ad_school_id:str | None = Field(None)
    ad_class_id: str | None = Field(None)
