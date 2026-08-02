import asyncio
from functools import wraps
from pathlib import Path
from typing import TypeVar

import aiofiles
import sqlalchemy

from src.exceptions import ServerInMaintenance
from src.exceptions import NotFound


def none_exc_handler(error=NotFound):
    def inner(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            res = await func(*args, **kwargs)
            if res is None:
                raise error
            return res

        return wrapper


    return inner

def operational_exc_handler():
    def inner(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except sqlalchemy.exc.OperationalError:
                path = Path(__file__).parent.parent.parent
                async with aiofiles.open(path / "maintenance.lock","w"):
                    pass
                raise ServerInMaintenance
        return wrapper
    return inner

class ExceptionMainCommand:
    def __init__(self, handler_func=None, exc=None,return_value=None) -> None:
        self.handler_func = handler_func
        self.raise_exc = exc
        self.return_value = return_value

    async def run(self):
        if self.raise_exc is None and self.handler_func is not None:
            if asyncio.iscoroutinefunction(self.handler_func):
                await self.handler_func()
            else:
                self.handler_func()
        elif self.return_value:
            return self.return_value
        else:
            raise self.raise_exc #type:ignore

T = TypeVar("T",bound=ExceptionMainCommand) #type:  ignore

def exc_handler[T: ExceptionMainCommand](error: type[Exception], handler: T): #type: ignore
    def wrapper(func):
        @wraps(func)
        async def inner(*args, **kwargs):
            try:
                if asyncio.iscoroutinefunction(func):
                    res = await func(*args, **kwargs)
                else:
                    res =  func(*args, **kwargs)
                return res
            except error:
                await handler.run()

        return inner

    return wrapper


