import random

from pydantic import BaseModel

from src.dto.schools import SchoolIdDTO
from src.consts import consts

# pyrefly: ignore [missing-module-attribute]
from src.dto.classes import UpdateClassModel, UserAddToClassSchema

# pyrefly: ignore [missing-module-attribute]
from src.dto.users import AddUserStaffDTO, ClassIdSchema, UpdateUserEntitySchema
from src.exceptions import NotFound, NotPermissions, UserInClass
from src.services import utils
from src.services.base import BaseService

# pyrefly: ignore [missing-import]
from src.systems.dto import UpdateUserStaffUOW


class UsersService(BaseService):
    async def check_admin_status(self, user_status) -> None:
        if user_status not in consts.admin_roles_for_actions:
            raise NotPermissions

    async def update_user_class(self, user: BaseModel, data: UserAddToClassSchema):
        query_to_get = await self.uow.users.get_item_by_filter(user_id=data.user_id)
        print(f"{query_to_get=}")
        if query_to_get.class_id == data.class_id: #type:ignore
            raise UserInClass

        update_model = UpdateClassModel(class_id=data.class_id)  #type:ignore
        # pyrefly: ignore [missing-attribute]
        stmt = await self.uow.users.update_data(data=update_model, user_id=query_to_get.user_id)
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

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def kick_from_class(self, user_id, class_id):
        stmt = await self.uow.users.update_data(
            ClassIdSchema(class_id=None), user_id=user_id, class_id=class_id,
        )
        await self.uow.commit()
        return stmt

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def kick_from_school(self, user_id, school_id):
        stmt = await self.uow.users.update_data(
            SchoolIdDTO(school_id=None), user_id=user_id, class_id=school_id,
        )
        await self.uow.commit()
        return stmt

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_all_staff_of_school(self, school_id):

        # pyrefly: ignore [missing-attribute]
        stmt = await self.uow.users.get_filtered_staff_of_school(
            roles=["teacher","admin_of_school"], school_id=school_id,
        )
        return stmt

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_staff_of_school_by_id(self, school_id,user_id):

        # pyrefly: ignore [missing-attribute]
        stmt = await self.uow.users.get_filtered_staff_of_school(
            roles=["teacher","admin_of_school"], school_id=school_id,user_id=user_id,
        )
        return stmt

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def add_user_to_school_staff(self,school_id:str,add_staff:AddUserStaffDTO):
        stmt = await self.uow.users.update_data(UpdateUserStaffUOW(user_status=add_staff.user_status,
                                                                   school_id=school_id),
                                                                   exclude_unset=True,
                                                                   user_id=add_staff.user_id)
        await self.uow.commit()
        return stmt


    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def kick_staff_of_school(self,user_id:str,school_id:str):
        stmt = await self.uow.users.update_data(UpdateUserStaffUOW(user_status="no_register",
                                                                   ),
                                                exclude_unset=True,
                                                school_id=school_id,
                                                user_id=user_id)
        await self.uow.commit()
        return stmt

