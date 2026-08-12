
from typing import Annotated

from fastapi import APIRouter, Depends
from dto.schools import SchoolDTO, SchoolsEntity
from src.modules.users.dto import AddUserStaffDTO, UserEntity
from src.modules.schools.service import SchoolsService
from src.modules.users.service import UsersService
from src.modules.schools.context import CurrentSchoolDTO
from starlette.responses import Response

from core.dependens import UowDep, admin_checker, authentication, get_user_of_school
from src.dto.ads import AdNewsDTO
from src.dto.response import ResponseMessageDTO
from src.services.ads import AdsService

router = APIRouter(prefix="/schools", tags=["schools"])


@router.get("/",dependencies=[Depends(authentication)])
async def get_all_schools(uow:UowDep):
    return await SchoolsService(uow).get_all()


@router.get("/{school_id}")
async def get_all_schools_by_id(school_id: str,uow:UowDep):
    return await SchoolsService(uow).get_by_id(school_id)


@router.post("/", dependencies=[Depends(admin_checker)],
             status_code=201)
async def create_school(school:SchoolDTO,
                        uow:UowDep):
    return await SchoolsService(uow).create_school(school)


@router.delete("/{school_id}",dependencies=[Depends(admin_checker)])
async def delete_school_by_id(school_id: str,uow:UowDep) -> SchoolsEntity:
    return await SchoolsService(uow).delete_school(school_id)


@router.patch("/edit/{school_id}")
async def path_info_of_school(school:SchoolDTO,
                              uow:UowDep,
                              school_id: str) -> SchoolsEntity:
    return await SchoolsService(uow).update_info_of_school(school_id,school)


@router.put("/edit/{school_id}")
async def put_school(school_id: str,
                     school: SchoolDTO,
                     uow: UowDep,
                     ) -> SchoolsEntity:
    return await SchoolsService(uow).update_info_of_school(school_id,school)




@router.post("/ads",
             status_code=201)
async def create_add(ads:AdNewsDTO,
                     uow:UowDep,
                     current_school: Annotated[CurrentSchoolDTO, Depends(get_user_of_school)]) -> AdNewsDTO:
    # pyrefly: ignore [bad-return, missing-argument, missing-attribute]
    return await AdsService(uow).add_news(data=ads,author_id=current_school.user.user_id,
                                          # pyrefly: ignore [missing-attribute, unexpected-keyword]
                                          school_id=current_school.school.school_id)


@router.get("/{school_id}/ads/all",dependencies=[Depends(get_user_of_school)])
async def get_all_ads(school_id: str,
                      uow:UowDep):
    return await uow.ads.get_data_by_filters(ad_school_id=school_id)



@router.delete("/{school_id}/users/{user_id}")
async def kick_user_into_school(uow:UowDep,school_id: str, user_id: str) -> ResponseMessageDTO:
    result =  await UsersService(uow).kick_from_school(user_id, school_id)
    return ResponseMessageDTO(
            message="Пользваотель успешно кикнут",
            status=True,
            data=result,
    )



@router.post("/{school_id}/staff/",
             status_code=201)
async def add_staff_to_school(uow:UowDep,
                              school_id: str,
                              response:Response,
                              add_staff:AddUserStaffDTO) -> ResponseMessageDTO:
     await UsersService(uow).add_user_to_school_staff(school_id,add_staff)
     response.set_cookie(key="__sid",value=school_id)
     return ResponseMessageDTO(
         message="Пользоватль успешно добавлен в персонал класса",
         status=True,
     )

@router.delete("/{school_id}/staff/{staff_id}")
async def kick_staff_of_school(school_id: str,
                               staff_id: str,
                               uow:UowDep,
                               user: Annotated[UserEntity, Depends(admin_checker)]):

    users = await UsersService(uow).kick_into_school(user, school_id, staff_id)
    return ResponseMessageDTO(
        message="Пользователь успешно кикнут с класса",
        data={
            "user_id":users.user_id,
        },
    )



@router.get("/staff/all")
async def get_all_staff(uow:UowDep,
                        school: Annotated[CurrentSchoolDTO, Depends(get_user_of_school)]) -> ResponseMessageDTO:
    # pyrefly: ignore [missing-attribute]
    return await UsersService(uow).get_all_staff_of_school(school_id=school.school.school_id)


@router.get("/{school_id}/staff/{staff_id}")
async def get_staff_by_id(uow:UowDep,school_id: str, staff_id: str,
                          school: Annotated[CurrentSchoolDTO, Depends(get_user_of_school)]) -> None:
    # pyrefly: ignore [missing-attribute]
    return await UsersService(uow).get_staff_of_school_by_id(school.school.school_id,staff_id)
