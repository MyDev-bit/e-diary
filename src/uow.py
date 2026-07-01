from sqlalchemy.ext.asyncio import AsyncSession

from src.repositories import *


class UnitOfWork:
    def __init__(self, session_factory) -> None:
        self.session_factory = session_factory

    async def __aenter__(self):
        self.session:AsyncSession = self.session_factory()
        self.users = UserRepository(self.session)
        self.users_sessions = SessionsRepository(self.session)
        self.classes = ClassesRepository(self.session)
        self.analysis = AnalysisRepository(self.session)
        self.ads = AdsRepository(self.session)
        self.likes = LikeRepository(self.session)
        self.notifications = NotificationRepository(self.session)
        self.schools = SchoolsRepository(self.session)
        return self

    async def __aexit__(self, *args, **kwargs):
        await self.session.rollback()
        await self.session.close()

    async def commit(self) -> None:
        await self.session.commit()
