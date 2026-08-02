import sys

from services.base import BaseService
from src.services import utils

if sys.version_info < (3,14):
    from uuid_utils import uuid7
else:
    from uuid import uuid7

class SchoolsService(BaseService):
    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_all(self):
        return await self.uow.schools.get_all()

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_by_id(self,id):
        return await self.uow.schools.get_item_by_filter(school_id=id)

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def create_school(self,create_school):

        res =  await self.uow.schools.add_data(**create_school.model_dump(),school_id=str(uuid7()))
        await self.uow.commit()
        return res



    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def delete_school(self,id:str):
        res =  await self.uow.schools.delete_entity(school_id=id)
        await self.uow.commit()
        return res

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def update_info_of_school(self,school_id:str,school):
        res =  await self.uow.schools.update_data(school_id=school_id,**school,exclude_unset=True)
        await self.uow.commit()
        return res
