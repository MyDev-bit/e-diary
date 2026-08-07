from dto import SchoolsEntity
from mappers.base import DataMapper


class SchoolsDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = SchoolsEntity
