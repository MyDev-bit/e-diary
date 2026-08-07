from src.core.config.config import settings
from src.connectors.redis_connector import RedisManager

redis_manager = RedisManager(host=settings.REDIS_URL.host,
                             port=settings.REDIS_URL.port)
