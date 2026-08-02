from fastapi import APIRouter
from starlette import status

from dto.marks import AddMarkDTO
from dto.response import ResponseMessageDTO
from src.api.dependens import UowDep

router = APIRouter(tags=["marks"],prefix="/marks")


@router.post("/{class_id}",
             response_model=ResponseMessageDTO,
             status_code=status.HTTP_201_CREATED)
async def add_mark(uow:UowDep,
                   class_id:str
                   ,mark:AddMarkDTO) -> None:
    pass


@router.get("/{class_id}/{mark_id}",
            response_model=ResponseMessageDTO)
async def get_mark(uow:UowDep,class_id:str,mark_id:str) -> None:
    pass

@router.delete("/{class_id}/{mark_id}",
            response_model=ResponseMessageDTO)
async def delete_mark(uow:UowDep,class_id:str,mark_id:str) -> None:
    pass
