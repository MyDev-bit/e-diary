from src.connectors.redis_connector import RedisManager
from src.uow import UnitOfWork


class BaseService:
    def __init__(self, uow: UnitOfWork,redis:RedisManager | None = None) -> None:
        self.uow = uow
        self.redis = redis
