import random

from pwdlib import PasswordHash
from pydantic import BaseModel
from sqlalchemy.exc import IntegrityError

from src.dto.users import UpdateUserEntitySchema
from src.exceptions import InAccount, InvalidCred, UserExists
from src.services.base import BaseService


class AuthService(BaseService):
    pwd_context = PasswordHash.recommended()

    def hash_password(self, password: str):
        return self.pwd_context.hash(password)

    async def authentication_with_password(self, model: BaseModel, password: str):
        user = await self.uow.users.get_item_by_filter(**model.model_dump())
        fake_hash = self.hash_password(str(random.randint(1, 10000000000000000000)))
        password_hash = user.user_password if user else fake_hash #type:ignore
        verify_password = self.verify_password(password=password, hash=password_hash)
        if user is None or verify_password is False:
            raise InvalidCred
        return user

    def verify_password(self, password: str, hash: str):
        return self.pwd_context.verify(password, hash)

    async def register_user(self, user_add: BaseModel, **kwargs):
        user = await self.uow.users.get_item_by_filter(user_name=user_add.user_name) #type:ignore
        if user is not None:
            raise InAccount

        hashed_password = self.hash_password(user_add.user_password) #type:ignore
        user_add_entity = user_add.model_copy(update={"user_password": hashed_password})
        try:
            new_user = await self.uow.users.add_data(
                **user_add_entity.model_dump(), **kwargs, class_id=None,
            )

            await self.uow.commit()
            return new_user
        except IntegrityError:
            raise UserExists

    async def login_user(self, login_dto: BaseModel):
        user_entity = UpdateUserEntitySchema(user_name=login_dto.user_name) #type:ignore
        user = await self.authentication_with_password(
            user_entity, password=login_dto.user_password, #type:ignore
        )

        return user
