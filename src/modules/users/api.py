import datetime
from datetime import timedelta
from typing import Annotated

from services.verification import VerificationService
from src.modules.users.use_cases import RegisterUserUseCase, LoginUseCase, UpdateUserNameUseCase, DeleteSubmitUserUseCase
from fastapi import APIRouter, Depends, Request
from fastapi_cache.decorator import cache
from src.modules.users.dto import (
    CheckCodeDTO,
    EditUserShema,
    UserEntity,
    UserLoginDTO,
    UserProfileDTO,
    UserProfileEditDTO,
    UserSchema,
)
from src.core.execeptions import InCorrectCode, NotPermissions
from src.modules.users.service import UsersService
from starlette.responses import Response

from core.dependens import UowDep, UserIDDTODep, authentication, user_authentication
from services.integrations import UsersIntegration
from src.dto.response import ResponseMessageDTO
from src.init import redis_manager
from src.services.auth import AuthService


router = APIRouter(tags=["users"], prefix="/users")


@router.post("/auth/register", status_code=201, response_model=UserSchema)
async def register_user(users_add: UserLoginDTO, response: Response, uow: UowDep):
    user = await RegisterUserUseCase(uow).run(users_add)
    expire = datetime.datetime.now(datetime.UTC) + timedelta(hours=4)
    response.set_cookie(
        key="s_id", value=user.new_session.session_id, expires=expire, httponly=True,
    )
    return UserSchema(user_name=user.new_user.user_name, user_id=user.new_user.user_id)


@router.get("/{user_id}", response_model=UserProfileDTO, dependencies=[Depends(authentication)])
@cache(expire=60)
async def get_user(uow: UowDep, user_id_dto: UserIDDTODep, user_id):
    users = UsersService(uow)
    user = await users.get_profile(user_id=user_id_dto.user_id)

    return UserProfileDTO(
        # pyrefly: ignore [missing-attribute]
        user_name=user.user_name, class_id=user.class_id, user_status=user.user_status,
    )


@router.post("/auth/login", status_code=200, response_model=UserProfileDTO)
async def login_user(login_dto: UserLoginDTO, response: Response, uow: UowDep):
    user = await LoginUseCase(uow).run(login_dto)

    response.set_cookie(
        key="s_id",
        value=user[1],
        expires=datetime.datetime.now(datetime.UTC) + timedelta(hours=4),
        httponly=True,
    )
    return UserProfileDTO(
        user_name=user.user_name, class_id=user.class_id, user_status=user.user_status,
    )


@router.put("/", status_code=200, response_model=UserProfileDTO,
            dependencies=[Depends(user_authentication)])
async def edit_profile(
    user_edit_dto: UserProfileEditDTO,
    uow: UowDep
):
    new_profile =await UpdateUserNameUseCase(uow).run(user_edit_dto)
    return UserProfileDTO(
        **new_profile.model_dump(),
    )


@router.post("/me/logout", status_code=200, response_model=ResponseMessageDTO)
async def logout(
    uow: UowDep, response: Response, correct_user: Annotated[UserEntity, Depends(user_authentication)],
):
    await uow.users_sessions.delete_all_sessions(user_id=correct_user.user_id)
    response.delete_cookie("s_id", httponly=True, secure=True)
    return ResponseMessageDTO(
        message="Вы вышли с аккаунта", time=datetime.datetime.now(datetime.UTC),
    )


@router.post("/me/delete/challenge", status_code=200)
async def delete_submit(uow: UowDep, correct_user: Annotated[UserEntity, Depends(user_authentication)]):
    code =await DeleteSubmitUserUseCase(uow).run(correct_user)
    return {"check_code": code, "user_id": correct_user.user_id}


@router.post("/me/delete/confirm", status_code=200, response_model=ResponseMessageDTO)
async def delete_confirm(
    check_code_dto: CheckCodeDTO, correct_user: Annotated[UserEntity, Depends(user_authentication)],
):
    await VerificationService(redis_manager).confirm_delete(correct_user, check_code_dto)
    return ResponseMessageDTO(status="correct", time=datetime.datetime.now(datetime.UTC)) #type:ignore


@router.delete("/me", status_code=200, response_model=ResponseMessageDTO)
async def delete_user(
    uow: UowDep, response: Response, correct_user: Annotated[UserEntity, Depends(user_authentication)],
):

    response.delete_cookie("s_id")
    return ResponseMessageDTO(
        status="successes", message="Пользователь удален", time=datetime.datetime.now(datetime.UTC),
    )


@router.get(
    "/",
    status_code=200,
    response_model=list[UserProfileDTO],
    dependencies=[Depends(user_authentication)],
)
async def get_all(uow: UowDep):
    users = UsersService(uow)
    return await users.get_all_users()
    # pyrefly: ignore [not-iterable]


@router.get("/notifications/all", response_model=ResponseMessageDTO)
async def get_all_notifications(uow: UowDep, user: Annotated[UserEntity, Depends(user_authentication)]):
    all_notifications = await uow.notifications.get_data_by_filters(user_id=user.user_id)
    return ResponseMessageDTO(
        message="Вы получили все уведомления",
        data=[notif.model_dump() for notif in all_notifications] or None,
        time=datetime.datetime.now(tz=datetime.UTC),
        status=True,
    )


@router.get("/me/sync", response_model=ResponseMessageDTO)
async def sync_account_with_db(
    request: Request, response: Response, user: Annotated[UserEntity, Depends(user_authentication)],
):
    class_cookie = request.cookies.get("c_id", None)
    if user.class_id is not None and class_cookie is None:
        response.set_cookie("c_id", user.class_id)
    return ResponseMessageDTO(message="Данные успешно синхронизированы")
