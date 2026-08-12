from pydantic import BaseModel
from src.modules.users.dto import UserEntity
from src.dto.sessions import SessionEntity

class UserRegisterActionModel(BaseModel):
    new_user:UserEntity
    new_session:SessionEntity
