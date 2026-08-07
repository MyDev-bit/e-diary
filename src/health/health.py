from typing import TypeVar

from redis.exceptions import ConnectionError

from adapters.init import bot_adapter
from core.dependens import get_unit_of_work
from core.logger import logger
from src.core.execeptions import ConnectError
from src.init import redis_manager

_T = TypeVar("_T")



async def health_check_db() -> _T:
    try:
        async for uow in get_unit_of_work():
            await uow.users.ping()
    except ConnectionRefusedError as e:
        error = "Ошибка подключение к базе данных."
        logger.exception(error)
        await bot_adapter.alert_exception(
            error_text=f"{e}", detail_error=f"{e.__class__.__name__}:{e}",
        )
        msg = f"{error}"
        raise ConnectError(msg) from e



async def health_check_redis() -> _T:
    try:
        await redis_manager.ping()
    except ConnectionError as e:
        error = "Ошибка подключения к редису."
        logger.exception(error)
        await bot_adapter.alert_exception(
            error_text=f"{e}", detail_error=f"{e.__class__.__name__}:{e}",
        )
        msg = f"{error}"
        raise ConnectError(msg) from e
