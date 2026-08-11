from src.models.clickhouse.models import metadata

metadata = metadata


def autogenerate():
    return metadata.items()

def get_client():
    return metadata.client
