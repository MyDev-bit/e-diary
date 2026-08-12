from src.mappers.mappers import MarksDataMapper
from src.modules.marks.model import Marks
from src.repositories.base import BaseRepository


class MarksRepository(BaseRepository):
    model = Marks
    mapper = MarksDataMapper
