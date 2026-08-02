from src.mappers.mappers import SchoolsDataMapper
from src.models import School
from src.repositories.base import BaseRepository


class SchoolsRepository(BaseRepository):
    model = School
    # pyrefly: ignore [bad-assignment]
    mapper = SchoolsDataMapper
