from src.mappers.mappers import MarksDataMapper
from model import Marks
from src.repositories.base import BaseRepository


class MarksRepository(BaseRepository):
    model = Marks
    mapper = MarksDataMapper
