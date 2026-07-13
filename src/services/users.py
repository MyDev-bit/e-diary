import random

from pydantic import BaseModel

from src.consts import consts
from src.dto.classes import UpdateModel, UserAddToClassSchema
from src.dto.users import ClassIdSchema, UpdateUserEntitySchema, UserEntity
from src.exceptions import NotFound, NotPermissions, UserInClass
from src.services import utils
from src.services.base import BaseService


class UsersService(BaseService):
    async def check_admin_status(self, user_status) -> None:
        if user_status not in consts.admin_roles_for_actions:
            raise NotPermissions

    async def update_user_class(self, user: BaseModel, data: UserAddToClassSchema):
        query_to_get = await self.uow.users.get_item_by_filter(user_id=data.user_id)
        print(f"{query_to_get=}")
        if query_to_get.class_id == data.class_id: #type:ignore
            raise UserInClass

        update_model = UpdateModel(class_id=data.class_id)  #type:ignore
        stmt = await self.uow.users.update_data(data=update_model, user_id=data.user_id)
        await self.uow.commit()
        return stmt

    async def get_profile(self, need_raise: bool = True, **filters):
        user = await self.uow.users.get_item_by_filter(**filters)
        if user is None:
            if need_raise:
                raise NotFound
            return None
        return user

    async def update_user_name(self, data: BaseModel):
        stmt = await self.uow.users.update_data(
            data=UpdateUserEntitySchema(user_name=data.new_user_name), user_id=data.user_id, # type:ignore
        )
        await self.uow.commit()
        return stmt

    async def challenge_generate_code(self):
        code = random.randint(100000, 200000)
        return str(code)

    async def delete_profile(self, user_id: str):
        stmt = await self.uow.users.delete_entity(user_id=user_id)
        await self.uow.commit()
        return stmt

    async def get_all_users(self):
        query = await self.uow.users.get_all()
        return query

    @utils.none_exc_handler()
    async def kick_from_class(self, user_id, class_id):
        stmt = await self.uow.users.update_data(
            ClassIdSchema(class_id=None), user_id=user_id, class_id=class_id,
        )
        await self.uow.commit()
        return stmt
