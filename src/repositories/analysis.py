from src.mappers.mappers import AnalysisDataMapper
from src.models.analysis import Analysis
from src.repositories.base import BaseRepository


class AnalysisRepository(BaseRepository):
    mapper = AnalysisDataMapper
    model = Analysis
