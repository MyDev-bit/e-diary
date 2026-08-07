from dto.users import UserEntity
from pydantic import BaseModel

from dto.sessions import SessionEntity


class UserRegisterActionContext(BaseModel):
    new_user:UserEntity
    new_session:SessionEntity


class UpdateUserStaffUOWContext(BaseModel):
    user_status:str | None = None
    school_id:str | None =None

