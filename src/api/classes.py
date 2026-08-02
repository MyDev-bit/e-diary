import datetime
import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Path, Query
from starlette.responses import Response

from services.integrations import UsersIntegration
from src.api.dependens import UowDep, admin_checker, get_user_of_class, user_authentication
from src.dto.ads import AdNewsDTO, AdResponseDTO
from src.dto.classes import (
    ClassCreateDTO,
    ClassDTO,
    ClassParams,
    ClassPatchDTO,
    UserAddToClassSchema,
)
from src.dto.response import ResponseMessageDTO
from src.dto.users import UserEntity
from src.services.ads import AdsService
from src.services.classes import ClassesService
from src.services.likes import LikesService
from src.services.notifications import NotificationService
from src.services.users import UsersService

router = APIRouter(tags=["classes"], prefix="/classes")


@router.get("/", dependencies=[Depends(user_authentication)], response_model=list[ClassDTO])
async def get_classes(uow: UowDep,
                      page:int | None= Query(default=None),
                      page_size:int | None = Query(default=None)):
    classes = ClassesService(uow)
    # pyrefly: ignore [missing-attribute]
    all_classes = await classes.get_paginated_class(per_page=page_size,page=page)
    return [ClassDTO.model_validate(class_obj) for class_obj in all_classes]


@router.get("/{class_id}", dependencies=[Depends(user_authentication)], response_model=ClassDTO)
async def get_class_by_id(uow: UowDep, class_id: Annotated[str, Path()]):
    classes = ClassesService(uow)
    class_entity = await classes.get_class_by_user_id(class_id=class_id)
    return ClassDTO.model_validate(class_entity)


@router.post("/users", status_code=200, response_model=ResponseMessageDTO)
async def add_user_to_class(
    uow: UowDep,
    response: Response,
    update_dto: UserAddToClassSchema,
    user: UserEntity = Depends(user_authentication),
):
    users = UsersService(uow)
    classes = ClassesService(uow)
    notification = NotificationService(uow)
    user_integration = UsersIntegration(first_service=users, second_service=classes)
    updated_class = await user_integration.update_user_class(data=update_dto, user=user)
    if user.user_id == updated_class.user_id:
        response.set_cookie("c_id", updated_class.class_id)
    await notification.add_notif(
        notification_user_uuid=update_dto.user_id,
        notification_uuid=str(uuid.uuid4()),
        notification_text="Вас добавили в класс",
    )
    return ResponseMessageDTO(
        message="Вы успешно включили пользователя в класс", time=datetime.datetime.now(datetime.UTC),
    )


@router.put(
    "/{class_id}/settings",
    status_code=200,
    response_model=ClassDTO,
    dependencies=[Depends(get_user_of_class)],
)
async def edit_class(uow: UowDep, edit_dto: ClassDTO, class_id: str):
    classes = ClassesService(uow)
    updated_class = await classes.update_class(data=edit_dto, class_id=class_id)
    return ClassDTO.model_validate(updated_class)


@router.post("/", status_code=201, response_model=ClassDTO)
async def create_class(
    uow: UowDep, create_dto: ClassCreateDTO, user: UserEntity = Depends(admin_checker),
):
    users = UsersService(uow)
    classes = ClassesService(uow)
    user_integration = UsersIntegration(first_service=users, second_service=classes)
    new_class = await user_integration.add_class(
        user_status=user.user_status, **create_dto.model_dump(),
    )

    return ClassDTO.model_validate(new_class)


@router.delete(
    "/{class_id}", response_model=ResponseMessageDTO, dependencies=[Depends(admin_checker)],
)
async def delete_class(uow: UowDep, class_id: str):
    classes = ClassesService(uow)
    await classes.delete_class(class_id=class_id)
    return ResponseMessageDTO(
        message="Класс успешно удален", time=datetime.datetime.now(datetime.UTC), status=True,
    )


@router.patch(
    "/{class_id}/settings", dependencies=[Depends(admin_checker)], response_model=ClassDTO,
)
async def patch_class(uow: UowDep, class_id: str, class_patch_dto: ClassPatchDTO):
    classes = ClassesService(uow)
    updated_class = await classes.update_class(
        data=class_patch_dto, exclude_unset=True, class_id=class_id,
    )
    return ClassDTO.model_validate(updated_class)


@router.get("/{class_id}/students", response_model=ResponseMessageDTO)
async def get_all_students(
    uow: UowDep, class_id: str, user: UserEntity = Depends(get_user_of_class),
):
    classes = ClassesService(uow)
    all_students = await classes.get_all_with_filter_status(
        class_id=class_id, user_class_id=user.class_id, need_status=["children"],
    )
    return ResponseMessageDTO(
        message={"with_status": ["children"]},
        data=[student.model_dump() for student in all_students] or None,
        time=datetime.datetime.now(datetime.UTC),
    )


@router.get("/{class_id}/teachers", response_model=ResponseMessageDTO)
async def get_all_teachers(
    uow: UowDep, class_id: str, user: UserEntity = Depends(get_user_of_class),
):
    classes = ClassesService(uow)
    all_students = await classes.get_all_with_filter_status(
        class_id=class_id, user_class_id=user.class_id, need_status=["teacher"],
    )
    return ResponseMessageDTO(
        message={"with_status": ["teacher"]},
        data=[student.model_dump() for student in all_students] or None,
        time=datetime.datetime.now(datetime.UTC),
    )


@router.get("/{class_id}/users", response_model=ResponseMessageDTO)
async def get_all_users(uow: UowDep, class_id: str, user: UserEntity = Depends(get_user_of_class)):
    classes = ClassesService(uow)
    with_status = ["teacher", "children"]
    all_students = await classes.get_all_with_filter_status(
        class_id=class_id, user_class_id=user.class_id, need_status=with_status,
    )
    print(all_students)
    return ResponseMessageDTO(
        message={"with_status": with_status},
        data=[student.model_dump() for student in all_students] or None,
        time=datetime.datetime.now(datetime.UTC),
    )


@router.get("/ads/all", status_code=200, response_model=list[AdResponseDTO])
async def get_all_ads(uow: UowDep, user: UserEntity = Depends(get_user_of_class)):
    news = AdsService(uow)
    print(user.class_id)
    return [
        # pyrefly: ignore [bad-argument-type]
        AdResponseDTO.model_validate(news) for news in await news.get_news(class_id=user.class_id)
    ]


@router.post("/ads", response_model=AdNewsDTO, status_code=201)
async def ad_news(uow: UowDep, ad_dto: AdNewsDTO, user: UserEntity = Depends(get_user_of_class)):
    news = AdsService(uow)
    # pyrefly: ignore [bad-argument-type]
    added_new = await news.add_news(data=ad_dto, class_id=user.class_id, author_id=user.user_id)
    print(f"{added_new=}")
    return AdNewsDTO.model_validate(added_new)


@router.get("/ads/{ad_id}", response_model=AdNewsDTO)
async def get_ad(ad_id: str, uow: UowDep, user: UserEntity = Depends(get_user_of_class)):
    news = AdsService(uow)
    # pyrefly: ignore [bad-argument-type]
    current_news = await news.get_certain_news(class_id=user.class_id, ad_id=ad_id)
    return AdNewsDTO.model_validate(current_news)


@router.post("/ads/{ad_id}/like", response_model=ResponseMessageDTO)
async def like_post(ad_id: str, uow: UowDep, user: UserEntity = Depends(get_user_of_class)):
    likes = LikesService(uow)
    notification = NotificationService(uow)
    ads = AdsService(uow)
    await likes.add_like(user_id=user.user_id, like_count=1, ad_id=ad_id)
    # pyrefly: ignore [bad-argument-type]
    current_ad = await ads.get_certain_news(class_id=user.class_id, ad_id=ad_id)
    await notification.add_notif(
        notification_user_uuid=current_ad.ad_author_id,
        notification_uuid=str(uuid.uuid4()),
        notification_text=f"Ваше объявление добавил в понравившиеся {user.user_name}",
    )
    return ResponseMessageDTO(
        message="Объявление успешно добавлено в понравившиеся",
        data={"ad_id": ad_id, "liked": True},
        time=datetime.datetime.now(tz=datetime.UTC),
    )


@router.get("/ads/{ad_id}/likes", response_model=ResponseMessageDTO)
async def get_likes_in_posts(
    ad_id: str, uow: UowDep, user: UserEntity = Depends(get_user_of_class),
):
    likes = LikesService(uow)
    all_likes = await likes.get_likes(post_id=ad_id, user_id=user.user_id)
    return ResponseMessageDTO(
        message="Лайки объявления успешно получены",
        data={"ad_id": ad_id, "likes": all_likes, "likes_count": len(all_likes)},
        status=True,
        time=datetime.datetime.now(tz=datetime.UTC),
    )


@router.post("/{class_id}/transfer", response_model=ResponseMessageDTO)
async def transfer_to_another_class(
    uow: UowDep,
    class_id: str,
    update_params: ClassParams,
    user: UserEntity = Depends(admin_checker),
):
    classes = ClassesService(uow)
    notification = NotificationService(uow)
    await classes.update_class(update_params, class_id=class_id)
    all_users_of_class = await classes.get_all_with_filter_status(
        class_id=class_id, need_status=["teacher", "children"],
    )
    for user_in_class in all_users_of_class:
        await notification.add_notif(
            notification_user_uuid=user_in_class.user_id,
            notification_uuid=str(uuid.uuid4()),
            notification_text="Ваш класс переведен в другую паралель",
        )
    return ResponseMessageDTO(
        message="Класс успешно переведён в новую параллель",
        time=datetime.datetime.now(tz=datetime.UTC),
        status=True,
    )


@router.delete("/{class_id}/users/{user_id}", response_model=ResponseMessageDTO)
async def kick_user_into_class(
    uow: UowDep, class_id: str, user_id: str, admin: UserEntity = Depends(admin_checker),
):
    users = UsersService(uow)
    await users.kick_from_class(user_id, class_id)
    return ResponseMessageDTO(message="Пользователь был успешно кикнут с класса")
