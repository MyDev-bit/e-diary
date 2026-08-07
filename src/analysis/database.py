import clickhouse_connect

from src.core.config.config import settings

client = clickhouse_connect.create_client(
    **settings.CLICK_HOUSE_DB.model_dump(),
)

