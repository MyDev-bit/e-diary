
from typing import TypeVar

from uow import UnitOfWork

_T = TypeVar("_T",bound=UnitOfWork)
_M = TypeVar("_M")

class BaseUseCases[T: UnitOfWork, M]:
    def __init__(self,uow) -> None:
        self.uow = uow



