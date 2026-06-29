from src.mappers.mappers import UsersDataMapper
from src.models.users import User
from src.repositories.base import BaseRepository


class UserRepository(BaseRepository):
    model = User
    mapper = UsersDataMapper
