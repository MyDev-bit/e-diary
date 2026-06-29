import uuid

from src.services import utils
from src.services.base import BaseService


class SessionsService(BaseService):
    async def generate_session(self):
        return str(uuid.uuid4())

    async def add_session(self, **data):
        session = await self.uow.users_sessions.add_data(**data)
        await self.uow.commit()
        return session

    @utils.none_exc_handler()
    async def delete_session(self, **data):
        delete_session_model = await self.uow.users_sessions.delete_entity(**data)
        await self.uow.commit()
        return delete_session_model

    async def get_session(self, **data):
        session = await self.uow.users_sessions.get_item_by_filter(**data)
        if session is None:
            return None
        return session

    async def delete_all_sessions(self, user_id: str):
        deleted_session_entity = await self.uow.users_sessions.delete_all_sessions(user_id)
        await self.uow.commit()
        return deleted_session_entity
