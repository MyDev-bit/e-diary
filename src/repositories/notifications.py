from src.mappers.mappers import NotificationDataMapper
from src.models import Notification
from src.repositories.base import BaseRepository


class NotificationRepository(BaseRepository):
    model = Notification
    # pyrefly: ignore [bad-assignment]
    mapper = NotificationDataMapper
