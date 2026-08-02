import clickhouse_connect

from src.config import settings

client = clickhouse_connect.create_client(
    # pyrefly: ignore [missing-attribute]
    **settings.CLICK_HOUSE_DB.model_dump(),
)

