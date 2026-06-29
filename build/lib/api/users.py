import datetime
import uuid
from datetime import timedelta

from fastapi import APIRouter, Depends, Request
from fastapi_cache.decorator import cache
from starlette.responses import Response

from src.api.dependens import UowDep, UserIDDTODep, authentication, user_authentication
from src.dto.response import ResponseMessageDTO
from src.dto.users import (
    CheckCodeDTO,
    EditUserShema,
    UserEntity,
    UserLoginDTO,
    UserProfileDTO,
    UserProfileEditDTO,
    UserSchema,
)
from src.exceptions import InCorrectCode, NotPermissions
from src.init import redis_manager
from src.integrations import UsersIntegration
from src.services.auth import AuthService
from src.services.notifications import NotificationService
from src.services.sessions import SessionsService
from src.services.users import UsersService

router = APIRouter(tags=["users"], prefix="/users")


@router.post("/auth/register", status_code=201, response_model=UserSchema)
async def register_user(users_add: UserLoginDTO, response: Response, uow: UowDep):
    auth = AuthService(uow)
    sessions = SessionsService(uow)
    user_id = str(uuid.uuid4())
    session_id = await sessions.generate_session()
    new_user = await auth.register_user(user_add=users_add, user_id=user_id)
    new_session = await sessions.add_session(
        user_name=users_add.user_name, user_id=user_id, session_id=session_id,
    )

    expire = datetime.datetime.now(datetime.UTC) + timedelta(hours=4)
    response.set_cookie(
        key="s_id", value=new_session.session_id, expires=expire, httponly=True, secure=True,
    )
    return UserSchema(user_name=new_user.user_name, user_id=new_user.user_id)


@router.get("/{user_id}", response_model=UserProfileDTO, dependencies=[Depends(authentication)])
@cache(expire=60)
async def get_user(uow: UowDep, user_id_dto: UserIDDTODep):
    users = UsersService(uow)
    user = await users.get_profile(user_id=user_id_dto.user_id)

    return UserProfileDTO(
        user_name=user.user_name, class_id=user.class_id, user_status=user.user_status,
    )


@router.post("/auth/login", status_code=200, response_model=UserProfileDTO)
async def login_user(login_dto: UserLoginDTO, response: Response, uow: UowDep):
    auth = AuthService(uow)
    sessions = SessionsService(uow)

    session_id = await sessions.generate_session()
    user = await auth.login_user(login_dto)
    await sessions.add_session(
        user_name=login_dto.user_name, user_id=user.user_id, session_id=session_id,
    )

    response.set_cookie(
        key="s_id",
        value=session_id,
        expires=datetime.datetime.now(datetime.UTC) + timedelta(hours=4),
        httponly=True,
        secure=True,
    )
    return UserProfileDTO(
        user_name=user.user_name, class_id=user.class_id, user_status=user.user_status,
    )


@router.put("/", status_code=200, response_model=UserProfileDTO)
async def edit_profile(
    user_edit_dto: UserProfileEditDTO,
    uow: UowDep,
    correct_user: UserEntity = Depends(user_authentication),
):
    users = UsersService(uow)
    auth = AuthService(uow)
    users_integration = UsersIntegration(auth, users)
    edit_entity = EditUserShema(
        old_user_name=user_edit_dto.old_user_name,
        new_user_name=user_edit_dto.new_user_name,
        user_password=user_edit_dto.user_password,
        user_id=correct_user.user_id,
    )
    new_profile = await users_integration.update_user_name(data=edit_entity)

    return UserProfileDTO(
        user_name=new_profile.user_name,
        class_id=new_profile.class_id,
        user_status=new_profile.user_status,
    )


@router.post("/me/logout", status_code=200, response_model=ResponseMessageDTO)
async def logout(
    uow: UowDep, response: Response, correct_user: UserEntity = Depends(user_authentication),
):
    sessions = SessionsService(uow)
    await sessions.delete_all_sessions(user_id=correct_user.user_id)
    response.delete_cookie("s_id", httponly=True, secure=True)
    return ResponseMessageDTO(
        message="Вы вышли с аккаунта", time=datetime.datetime.now(datetime.UTC),
    )


@router.post("/me/delete/challenge", status_code=200)
async def delete_submit(uow: UowDep, correct_user: UserEntity = Depends(user_authentication)):
    user = UsersService(uow)
    code = await user.challenge_generate_code()
    code_in_redis = await redis_manager.get(f"code::{correct_user.user_id}")

    if code_in_redis is not None:
        raise NotPermissions
    await redis_manager.set(f"code::{correct_user.user_id}".encode(), code.encode("utf-8"), exp=60)

    return {"check_code": code, "user_id": correct_user.user_id}


@router.post("/me/delete/confirm", status_code=200, response_model=ResponseMessageDTO)
async def delete_confirm(
    check_code_dto: CheckCodeDTO, correct_user: UserEntity = Depends(user_authentication),
):
    code = await redis_manager.get(f"code::{correct_user.user_id}") or False
    if code is False or check_code_dto.code != code.decode("utf-8"):
        raise InCorrectCode

    await redis_manager.delete(f"code::{correct_user.user_id}")
    await redis_manager.set(f"{correct_user.user_id}::delete".encode(), b"1", exp=60, nx=True)
    return ResponseMessageDTO(status="correct", time=datetime.datetime.now(datetime.UTC))


@router.delete("/me", status_code=200, response_model=ResponseMessageDTO)
async def delete_user(
    uow: UowDep, response: Response, correct_user: UserEntity = Depends(user_authentication),
):
    user = UsersService(uow)
    status_delete = await redis_manager.get(f"{correct_user.user_id}::delete")
    if status_delete is None or status_delete.decode("utf-8") != "1":
        raise NotPermissions
    sessions = SessionsService(uow)
    await sessions.delete_all_sessions(user_id=correct_user.user_id)
    await user.delete_profile(user_id=correct_user.user_id)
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
    all_users = await users.get_all_users()
    user_profiles = [UserProfileDTO.model_validate(user) for user in all_users]
    return user_profiles


@router.get("/notifications/all", response_model=ResponseMessageDTO)
async def get_all_notifications(uow: UowDep, user: UserEntity = Depends(user_authentication)):
    notification = NotificationService(uow)
    all_notifications = await notification.read_notif(user_id=user.user_id)
    return ResponseMessageDTO(
        message="Вы получили все уведомления",
        data=[notif.model_dump() for notif in all_notifications] or None,
        time=datetime.datetime.now(tz=datetime.UTC),
        status=True,
    )


@router.get("/me/sync", response_model=ResponseMessageDTO)
async def sync_account_with_db(
    request: Request, response: Response, user: UserEntity = Depends(user_authentication),
):
    class_cookie = request.cookies.get("c_id", None)
    if user.class_id is not None and class_cookie is None:
        response.set_cookie("c_id", user.class_id)
    return ResponseMessageDTO(message="Данные успешно синхронизированы")
