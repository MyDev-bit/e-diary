
from httpx import AsyncClient
from src.modules.classes.dto import ClassDTO
from src.modules.users.dto import UserSchema


class CookiesContext:
    def __init__(self,
                 s_id:str | None,
                 _a_uuid:str | None = None,
                 _a_d:str | None= None,
                 language:str | None= None) -> None:
        self.s_id = s_id
        self._a_uuid = _a_uuid
        self._a_d = _a_d
        self.language = language


class TestContext:
    def __init__(self,
                 ac:AsyncClient | None = None,
                 cookies:CookiesContext | None= None,
                 response_register:UserSchema | None = None,
                 class_entity: ClassDTO | None = None,
                 ) -> None:
        self.ac = ac
        self.cookies = cookies
        self.response_register = response_register
        self.class_entity = class_entity
