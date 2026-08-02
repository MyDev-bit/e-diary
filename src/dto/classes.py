from pydantic import BaseModel, Field
from pydantic_settings import SettingsConfigDict

from src.consts import consts


class ClassesEntity(BaseModel):
    class_id: str
    school_id: str
    class_name: str
    head_teacher: str
    class_letter: str
    class_level: str
    model_config = SettingsConfigDict(from_attributes=True)


class ClassParams(BaseModel):
    # pyrefly: ignore [bad-assignment]
    class_letter: consts.letters | str = Field(None)
    # pyrefly: ignore [bad-assignment]
    class_level: consts.levels | str = Field(None)

    model_config = SettingsConfigDict(from_attributes=True)


class ClassDTO(ClassParams):
    class_name: str
    head_teacher: str
    model_config = SettingsConfigDict(from_attributes=True)


class ClassPatchDTO(ClassParams):
    class_name: str | None = Field(None)
    head_teacher: str | None = Field(None)


class GetStudentsEntity(BaseModel):
    class_name: str
    user_name: str

    model_config = SettingsConfigDict(from_attributes=True)


class UpdateModel(ClassParams):
    class_id: str

class UpdateClassModel(BaseModel):
    class_id: str
    model_config = SettingsConfigDict(from_attributes=True)

class ClassCreateDTO(ClassDTO):
    school_id: str


class UserAddToClassSchema(BaseModel):
    class_id: str
    user_id: str

    model_config = SettingsConfigDict(from_attributes=True)
