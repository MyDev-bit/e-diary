from src.analysis.models.users import metadata

metadata = metadata


def autogenerate():
    return metadata.items()


def get_client():
    return metadata.client
