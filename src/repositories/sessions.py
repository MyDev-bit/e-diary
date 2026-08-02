from sqlalchemy import delete

from src.mappers.mappers import SessionsDataMapper
from src.models.sessions import Session
from src.repositories.base import BaseRepository


class SessionsRepository(BaseRepository):
    model = Session
    # pyrefly: ignore [bad-assignment]
    mapper = SessionsDataMapper

    async def delete_all_sessions(self, user_id):
        stmt = delete(self.model).filter(self.model.user_id.in_((user_id,))).returning(self.model) #type:ignore
        res = await self.session.execute(stmt)
        models = res.scalars().all()
        if models is None:
            return None

        return [self.mapper.to_domain_entity(model) for model in models]
