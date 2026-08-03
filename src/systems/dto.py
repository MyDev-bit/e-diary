
from pydantic import BaseModel, Field

from src.dto.schools import SchoolsEntity
from src.dto.users import UserEntity


class ClickHouseURL(BaseModel):
    host: str | None = None
    username: str | None = None
    password: str | None = None
    port: int | None = None
    database:str | None = None

class CurrentSchoolDTO(BaseModel):
    user: UserEntity | None = Field(None)
    school:type[SchoolsEntity] | None = Field(None)

class UpdateUserStaffUOW(BaseModel):
    user_status:str | None = None
    school_id:str | None =None

class RedisURL(BaseModel):
    host: str
    port: int
    link:str
