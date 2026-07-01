from pydantic import BaseModel
from pydantic_settings import SettingsConfigDict


class SchoolsEntity(BaseModel):
    school_id:str
    school_name:str
    school_description:str

    model_config = SettingsConfigDict(from_attributes=True,
                                      extra="ignore")
    
