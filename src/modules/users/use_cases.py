
from src.core.execeptions import NotPermissions
from uuid_utils import uuid7
from src.modules.users.schemas import UserRegisterActionModel
from src.modules.users.service import UsersService
from core.actions.base import BaseUseCases
from src.init import redis_manager
from services.verification import VerificationService
from src.services.auth import AuthService
from src.modules.users.dto import EditUserShema,AuthEntity
from uow import UnitOfWork


class LoginUseCase(BaseUseCases):
    async def run(self,login_dto):
        auth = AuthService(self.uow)
        session_id = str(uuid7())
        user = await auth.login_user(login_dto)
        await self.uow.notifications.add_data(
            user_name=login_dto.user_name, user_id=user.user_id, session_id=session_id,
        )
        return [user,session_id]

class RegisterUserUseCase(BaseUseCases[UnitOfWork,UserRegisterActionModel]):

    async def run(self,users_add):
        auth = AuthService(self.uow)
        user_id = str(uuid7())
        session_id = str(uuid7())
        new_user = await auth.register_user(user_add=users_add, user_id=user_id)
        new_session = await self.uow.users_sessions.add_data(
            user_name=users_add.user_name, user_id=user_id, session_id=session_id,
        )
        return UserRegisterActionModel(new_user=new_user, new_session=new_session)



class UpdateUserNameUseCase(BaseUseCases):
    async def run(self,user_edit_dto):
        # pyrefly: ignore [missing-attribute]
        users = UsersService(self.uow)
        auth = AuthService(self.uow)
        data = EditUserShema(
            **user_edit_dto.model_dump(),
        )
        model = AuthEntity(user_id=data.user_id)
        await auth.authentication_with_password(model=model, password=data.user_password)
        return await users.update_user_name(data)


class DeleteSubmitUserUseCase(BaseUseCases):
    async def run(self,correct_user):
        user = UsersService(self.uow)
        code = await user.challenge_generate_code()
        verf = VerificationService(self.uow, redis=redis_manager)
        await verf.delete_submit(correct_user,code)
        return code


class DeleteUserUseCase(BaseUseCases):
    async def run(self,correct_user):
        user = UsersService(self.uow)
        status_delete = await redis_manager.get(f"{correct_user.user_id}::delete")
        if status_delete is None or status_delete.decode("utf-8") != "1":
            raise NotPermissions
        await self.uow.users_sessions.delete_all_sessions(user_id=correct_user.user_id)
        await user.delete_profile(user_id=correct_user.user_id)

