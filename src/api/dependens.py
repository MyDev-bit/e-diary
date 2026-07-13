from typing import Annotated, Union

from fastapi import Depends, Request

from src.consts import consts
from src.databace import async_session_maker
from src.dto.users import UserEntity, UserIDLoadDTO
from src.exceptions import NotInAccount, NotPermissions
from src.services.sessions import SessionsService
from src.services.users import UsersService
from src.uow import UnitOfWork


async def get_unit_of_work():
    async with UnitOfWork(session_factory=async_session_maker) as uow:
        yield uow



UowDep = Annotated[UnitOfWork, Depends(get_unit_of_work)]
UserIDDTODep = Annotated[UserIDLoadDTO, Depends(UserIDLoadDTO)]


def authentication(request: Request):
    cookie = request.cookies.get("s_id", None)
    if cookie is None:
        return None
    return cookie


async def get_correct_user(uow: UowDep, credentials_authentication: str = Depends(authentication)):
    if credentials_authentication is None:
        return None
    sessions = SessionsService(uow)
    session = await sessions.get_session(session_id=credentials_authentication)

    if session is None:
        return None
    users = UsersService(uow)
    user = await users.get_profile(user_id=session.user_id)
    if user is None:
        return None
    return user


async def user_authentication(user: UserEntity | None = Depends(get_correct_user)):
    if user is None:
        raise NotInAccount
    return user


async def admin_checker(user: UserEntity = Depends(user_authentication)):
    if user.user_status not in consts.admin_roles_for_actions:
        raise NotPermissions
    return user


def get_class_cookie(request: Request):
    class_cookie = request.cookies.get("c_id", None)

    if class_cookie is None:
        raise NotPermissions
    return class_cookie


async def get_user_of_class(
    uow: UowDep,
    user: Union[UserEntity,None]  = Depends(user_authentication) , # type:ignore
    class_cookie: str = Depends(get_class_cookie),
):
    users = UsersService(uow)
    user = await users.get_profile(user_id=user.user_id, class_id=class_cookie)
    if user is None:
        raise NotPermissions
    return user
