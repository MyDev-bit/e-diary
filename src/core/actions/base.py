

from uow import UnitOfWork


class BaseUseCases[T: UnitOfWork, M]:
    def __init__(self,uow:UnitOfWork,redis = None) -> None:
        self.uow = uow
        self.redis = redis



