import asyncio
from functools import wraps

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


class ExceptionMainCommand:
    def __init__(self, handler_func=None, exc=None,return_value=None) -> None:
        self.handler_func = handler_func
        self.raise_exc = exc
        self.return_value = return_value

    async def run(self):
        if self.raise_exc is None:
            if asyncio.iscoroutinefunction(self.handler_func):
                await self.handler_func()
            else:
                self.handler_func()
        else:
            if self.return_value:
                return self.return_value
            else:
                raise self.raise_exc


def exc_handler[T: ExceptionMainCommand](error: type[Exception], handler: T):
    def wrapper(func):
        @wraps(func)
        async def inner(*args, **kwargs):
            try:
                if not isinstance(error, Exception) or not isinstance(error, Exception):
                    raise TypeError("error must be Exception class")
                res = func(*args, **kwargs)
                return res
            except error:
                await handler.run()

        return inner

    return wrapper


