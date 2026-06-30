from pytest import fixture
from httpx import AsyncClient,ASGITransport
from src.api.dependens import get_unit_of_work
from src.config import settings
from src.databace import async_session_maker_null_pool
from src.main import app
from src.uow import UnitOfWork


async def test_check_mode():
    assert settings.MODE == "TEST"


async def get_uow_test():
    async with UnitOfWork(session_factory=async_session_maker_null_pool) as uow:
        yield uow

app.dependency_overrides[get_unit_of_work] = get_uow_test


@fixture(scope="session")
async def db():
    async for db in get_uow_test():
        yield db



@fixture(scope="session")
async def ac():
    async with AsyncClient(transport=ASGITransport(app)) as ac:
        yield ac

