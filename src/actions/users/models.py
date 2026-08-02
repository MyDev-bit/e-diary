from pydantic import BaseModel

from dto.sessions import SessionEntity
from dto.users import UserEntity


class UserRegisterActionModel(BaseModel):
    new_user:UserEntity
    new_session:SessionEntity
