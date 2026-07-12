from src.config import settings
import clickhouse_connect


client = clickhouse_connect.create_client(
    **settings.CLICK_HOUSE_DB.model_dump()
)

client.insert()