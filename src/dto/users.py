from typing import Annotated

from fastapi import Path
from pydantic import BaseModel
from pydantic_settings import SettingsConfigDict

from src.consts import consts


class UserIDLoadDTO(BaseModel):
    user_id: Annotated[str, Path()]


class UserSchema(BaseModel):
    user_name: str
    user_id: str


class UserLoginDTO(BaseModel):
    user_name: str

    model_config = SettingsConfigDict(from_attributes=True)
    user_password: str


class UserProfileEditDTO(BaseModel):
    old_user_name: str
    new_user_name: str
    model_config = SettingsConfigDict(from_attributes=True)
    user_password: str


class UserEntity(UserSchema):
    user_status: consts.roles
    class_id: str | None = None
    user_id: str
    user_password: str
    model_config = SettingsConfigDict(from_attributes=True,extra="ignore")


class ClassIdSchema(BaseModel):
    class_id: str | None

    model_config = SettingsConfigDict(from_attributes=True)


class UserProfileDTO(ClassIdSchema):
    user_name: str

    user_status: str

    model_config = SettingsConfigDict(from_attributes=True)


class UpdateUserEntitySchema(BaseModel):
    user_name: str

    model_config = SettingsConfigDict(from_attributes=True)


class EditUserShema(UserProfileEditDTO):
    user_id: str


class AuthEntity(BaseModel):
    user_id: str


class CheckCodeDTO(BaseModel):
    code: str


class AddUserStaffDTO(BaseModel):
    user_id:str
    user_status:str
