from typing import Annotated
from uuid import uuid7

from fastapi import APIRouter, Depends
from src.dto.marks import AddMarkDTO
from src.services.marks import MarksService
from starlette import status

from core.dependens import CurrentSchoolDTO, UowDep, authentication, get_current_class_of_school
from src.dto.response import ResponseMessageDTO
from src.services.notifications import NotificationService

router = APIRouter(tags=["marks"],prefix="/marks")




@router.post("/",
             status_code=status.HTTP_201_CREATED)
async def add_mark(uow:UowDep,
                   mark:AddMarkDTO,
                   manage: Annotated[CurrentSchoolDTO, Depends(get_current_class_of_school)]) -> ResponseMessageDTO:
    marks = MarksService(uow)
    await add_notif(uow,mark.user_id,f"Вам поставили в журнал {mark.mark}."
                                        f"Выставил оценку {manage.user.user_name}")
    mark_new = await marks.add_mark(**mark.model_dump(),class_id=manage.user.class_id,
                         school_id=manage.school.school_id)

    return ResponseMessageDTO(message="Оценка добавлена",data={"mark_id":mark_new.mark_id})


@router.get("/{class_id}/{mark_id}")
async def get_mark(uow:UowDep,class_id:str,mark_id:str,
                   session_id = Depends(authentication),
                   manage = Depends(get_current_class_of_school)) -> ResponseMessageDTO:
    marks = MarksService(uow)
    mark = await marks.get_mark(manage, class_id, mark_id)
    return ResponseMessageDTO(
        message="Информация об оценке",
        status=True,
        data={"mark_id":mark.mark_id,
              "mark":mark.mark},
        session_id=session_id,

    )


@router.delete("/{class_id}/{mark_id}")
async def delete_mark(uow:UowDep,class_id:str,mark_id:str) -> ResponseMessageDTO:
    marks = MarksService(uow)
    await marks.delete_mark_by_id(mark_id, class_id)
    return ResponseMessageDTO(message="Оценка успешно удалена")
