import uuid

from sqladmin.authentication import AuthenticationBackend
from src.modules.users.dto import UserLoginDTO
from src.core.execeptions import InvalidCred
from starlette.requests import Request

from databace import async_session_maker
from src.services.auth import AuthService
from src.uow import UnitOfWork


class AdminAuth(AuthenticationBackend):
    async def login(self, request: Request) -> bool:

        form = await request.form()
        username, password = form["username"], form["password"]
        async with UnitOfWork(session_factory=async_session_maker) as uow:
            auth = AuthService(uow)

            # pyrefly: ignore [bad-argument-type]
            login_dto = UserLoginDTO(user_name=username, user_password=password)
            try:
                user = await auth.login_user(login_dto)
                if user.user_status == "admin":
                    session_id = uuid.uuid4()
                    request.session.update({"s_id_adm": str(session_id)})
                    return True

                return False
            except InvalidCred:
                return False

    async def logout(self, request: Request) -> bool:
        # Usually you'd want to just clear the session
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> bool:
        token = request.session.get("s_id_adm")
        return token is not None

        # Check the token in depth
