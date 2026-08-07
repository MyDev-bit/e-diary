from src.mappers.mappers import DataMapper
from src.modules.classes.dto import ClassesEntity


class ClassesDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = ClassesEntity
