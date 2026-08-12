from src.modules.schools.mapper import SchoolsDataMapper
from src.modules.schools.model import School
from src.repositories.base import BaseRepository


class SchoolsRepository(BaseRepository):
    model = School
    # pyrefly: ignore [bad-assignment]
    mapper = SchoolsDataMapper
