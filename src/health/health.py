from redis.exceptions import ConnectionError

# pyrefly: ignore [missing-import]
from adapters.init import bot_adapter
from core.logger import logger
from src.api.dependens import get_unit_of_work
from src.exceptions import ConnectError
from src.init import redis_manager


async def health_check_db() -> None:
    try:
        async for uow in get_unit_of_work():
            await uow.users.ping()
    except ConnectionRefusedError as e:
        error = "Ошибка подключение к базе данных."
        logger.exception(error)
        await bot_adapter.alert_exception(
            error_text=f"{e}", detail_error=f"{e.__class__.__name__}:{e}",
        )
        raise ConnectError(f"{error}") from e


async def health_check_redis() -> None:
    try:
        await redis_manager.ping()
    except ConnectionError as e:
        error = "Ошибка подключения к редису."
        logger.exception(error)
        await bot_adapter.alert_exception(
            error_text=f"{e}", detail_error=f"{e.__class__.__name__}:{e}",
        )
        raise ConnectError(f"{error}") from e
