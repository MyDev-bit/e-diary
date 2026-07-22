from dataclasses import dataclass
from httpx import AsyncClient
from src.dto.classes import ClassDTO
from src.dto.users import UserSchema


@dataclass
class CookiesContext:
    s_id:str | None = None
    _a_uuid:str | None = None
    _a_d:str | None= None
    language:str | None= None

@dataclass
class TestContext:
    ac:AsyncClient | None = None
    cookies:CookiesContext | None= None
    response_register:UserSchema | None= None
    class_entity:ClassDTO | None = None
