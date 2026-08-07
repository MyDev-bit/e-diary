from pydantic import BaseModel,Field
from dto import SchoolsEntity
from modules.users.dto import UserEntity


class CurrentSchoolDTO(BaseModel):
    user: UserEntity | None = Field(None)
    school: SchoolsEntity | None = Field(None)
