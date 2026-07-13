from dataclasses import dataclass
from unittest.mock import patch
from uuid import uuid7

from httpx import ASGITransport, AsyncClient
from pytest import fixture

from src.api.dependens import get_unit_of_work
from src.config import settings
from src.databace import Base, async_session_maker_null_pool, engine
from src.dto.classes import ClassDTO
from src.dto.users import UserLoginDTO, UserSchema

patch("fastapi_cache.decorator.cache",lambda *a,**k:lambda f:f).start()
from src.main import app
from src.uow import UnitOfWork


async def test_check_mode() -> None:
    assert settings.MODE == "TEST"


async def get_uow_test():
    async with UnitOfWork(session_factory=async_session_maker_null_pool) as uow:
        yield uow

app.dependency_overrides[get_unit_of_work] = get_uow_test


@fixture(scope="session")
async def db():
    async for db in get_uow_test():
        yield db


@fixture(scope="session",autouse=True)
async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@fixture(scope="session")
async def ac():
    async with AsyncClient(transport=ASGITransport(app),base_url="http://test") as ac:
        yield ac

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

@fixture(scope="function")
async def account(ac):
    user_name = f"u_{uuid7()}"
    user_dto =  UserLoginDTO(user_name=user_name,user_password="password")

    response = await ac.post("/users/auth/register",json=user_dto.model_dump(),headers={'Accept-Language':
                                                                                           "ru-RU"})

    print(f"{response.cookies}=")
    yield TestContext(ac=ac,cookies=CookiesContext(**response.cookies),
                      response_register=UserSchema(**response.json()))



