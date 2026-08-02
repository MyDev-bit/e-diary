import uuid

from pydantic import BaseModel
from sqlalchemy.exc import IntegrityError

from src.exceptions import NotPermissions, NotWroteAllData
from src.services import utils
from src.services.base import BaseService
from src.services.utils import ExceptionMainCommand


class ClassesService(BaseService):
    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_all_classes(self):
        all_classes = await self.uow.classes.get_all()
        return all_classes

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_class_by_user_id(self, **filters):
        class_entity = await self.uow.classes.get_item_by_filter(**filters)
        return class_entity

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def update_class(self, data: BaseModel, exclude_unset: bool = False, **filters):
        updated_class_entity = await self.uow.classes.update_data(
            data=data, exclude_unset=exclude_unset, **filters,
        )
        await self.uow.commit()
        return updated_class_entity

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.exc_handler(IntegrityError, ExceptionMainCommand(exc=NotWroteAllData))
    async def add_class(self, **data):
        class_id = str(uuid.uuid4())
        updated_class = await self.uow.classes.add_data(**data, class_id=class_id)
        await self.uow.commit()
        return updated_class

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def delete_class(self, class_id: str):
        deleted_class = await self.uow.classes.delete_entity(class_id=class_id)
        await self.uow.commit()
        return deleted_class

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_all_with_filter_status(
        self, class_id: str, need_status: list[str], user_class_id: str | None = None,
    ):
        if user_class_id is not None and user_class_id != class_id:
            raise NotPermissions
        all_students_in_class = await self.uow.classes.get_all_with_status_filter(
            class_id=class_id, need_status=need_status,
        )
        return all_students_in_class

    async def get_paginated_class(self,per_page: int | None= None,
                                  page: int | None= None):
        # pyrefly: ignore [missing-attribute]
        res = await self.uow.classes.get_paginated_classes(per_page=per_page, page=page)
        return res
