from typing import Annotated

from fastapi import Depends, Request
from services.schools import SchoolsService
from src.modules.schools.context import CurrentSchoolDTO

from databace import async_session_maker
from src.core.consts import consts
from src.modules.users.dto import UserEntity, UserIDLoadDTO
from src.core.execeptions import NotInAccount, NotPermissions

from src.modules.users.service import UsersService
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
    session = await uow.users_sessions.get_data_by_filters(session_id=credentials_authentication)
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


def get_school_cookie(request: Request):
    school_cookie = request.cookies.get("__sid", None)
    if school_cookie is None:
        raise NotPermissions
    return school_cookie

async def get_user_of_class(
    uow: UowDep,
    user: UserEntity | None  = Depends(user_authentication) , # type:ignore
    class_cookie: str = Depends(get_class_cookie),
):
    users = UsersService(uow)
    user = await users.get_profile(user_id=user.user_id, class_id=class_cookie)
    if user is None:
        raise NotPermissions
    return user



async def get_user_of_school(
        uow: UowDep,
        user: UserEntity | None = Depends(user_authentication),
        school_cookie: str = Depends(get_school_cookie),
) -> CurrentSchoolDTO:
    school = SchoolsService(uow)
    current_school = await school.get_by_id(school_cookie)
    if current_school is None:
        raise NotPermissions
    return CurrentSchoolDTO(user=user, school=current_school)

async def get_current_class_of_school(
    user: CurrentSchoolDTO | None = Depends(get_user_of_school),
    user_of_classes: UserEntity | None = Depends(get_user_of_class),
):
    if user.user.class_id!=user_of_classes.class_id:
        raise NotPermissions

    return user


