import uuid

from actions.base import BaseUseCases
from actions.users.models import UserRegisterActionModel
from src.services.auth import AuthService
from src.services.sessions import SessionsService
from uow import UnitOfWork


class RegisterUserUseCase(BaseUseCases[UnitOfWork,UserRegisterActionModel]):

    async def run(self,users_add):
        auth = AuthService(self.uow)
        sessions = SessionsService(self.uow)
        user_id = str(uuid.uuid4())
        session_id = await sessions.generate_session()
        new_user = await auth.register_user(user_add=users_add, user_id=user_id)
        new_session = await sessions.add_session(
            user_name=users_add.user_name, user_id=user_id, session_id=session_id,
        )
        return UserRegisterActionModel(new_user=new_user, new_session=new_session)


