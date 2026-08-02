from src.mappers.mappers import LikesDataMapper
from src.models.likes import Like
from src.repositories.base import BaseRepository


class LikeRepository(BaseRepository):
    model = Like
    # pyrefly: ignore [bad-assignment]
    mapper = LikesDataMapper
