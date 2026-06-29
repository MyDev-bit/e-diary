from src.repositories.ads import AdsRepository
from src.repositories.analysis import AnalysisRepository
from src.repositories.classes import ClassesRepository
from src.repositories.likes import LikeRepository
from src.repositories.notifications import NotificationRepository
from src.repositories.sessions import SessionsRepository
from src.repositories.users import UserRepository


class UnitOfWork:
    def __init__(self, session_factory):
        self.session_factory = session_factory

    async def __aenter__(self):
        self.session = self.session_factory()
        self.users = UserRepository(self.session)
        self.users_sessions = SessionsRepository(self.session)
        self.classes = ClassesRepository(self.session)
        self.analysis = AnalysisRepository(self.session)
        self.ads = AdsRepository(self.session)
        self.likes = LikeRepository(self.session)
        self.notifications = NotificationRepository(self.session)
        return self

    async def __aexit__(self, *args, **kwargs):
        await self.session.rollback()
        await self.session.close()

    async def commit(self):
        await self.session.commit()
