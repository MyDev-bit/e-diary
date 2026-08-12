from src.core.execeptions import NotPermissions
from src.modules.schools.context import CurrentSchoolDTO
from uuid_utils import uuid7

from src.services import utils
from src.services.base import BaseService


class MarksService(BaseService):

    @utils.none_exc_handler()
    @utils.operational_exc_handler()
    async def add_mark(self,**items):
        stmt = await self.uow.marks.add_data(**items,mark_id=str(uuid7()))
        await self.uow.commit()
        return stmt


    @utils.none_exc_handler()
    @utils.operational_exc_handler()
    async def get_mark(self,manage:CurrentSchoolDTO,class_id,mark_id):
        if manage.user.class_id == class_id:
            return await self.uow.marks.get_item_by_filter(class_id=class_id,mark_id=mark_id)
        raise NotPermissions


    @utils.none_exc_handler()
    @utils.operational_exc_handler()
    async def delete_mark_by_id(self,mark_id,class_id):
        stmt = await self.uow.marks.delete_entity(mark_id=mark_id,class_id=class_id)
        await self.uow.commit()
        return stmt
