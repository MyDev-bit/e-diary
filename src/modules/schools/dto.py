import datetime

from pydantic import BaseModel, Field, model_serializer
from pydantic_settings import SettingsConfigDict


class SchoolsEntity(BaseModel):
    school_id:str
    school_name:str
    school_description:str

    model_config = SettingsConfigDict(from_attributes=True,
                                      extra="ignore")

    @model_serializer
    def json_school_dict(self):
        return {"school_id":self.school_id,
                "school_name":self.school_name,
                "school_description":self.school_description,
                "time": datetime.datetime.now(tz=datetime.UTC),
                "unix-time": str(datetime.datetime.now(tz=datetime.UTC).timestamp())}



class SchoolDTO(BaseModel):
    school_name: str | None = Field(None)
    school_description: str | None = Field(None)


class SchoolIdDTO(BaseModel):
    school_id: str | None = Field(None)

class UpdateSchoolDTO(BaseModel):
    school_id: str | None = Field(None)
