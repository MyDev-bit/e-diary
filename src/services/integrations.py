
import asyncio

from pydantic import BaseModel

from src.dto.users import AuthEntity


class BaseIntegration:
    def __init__(self, first_service, second_service) -> None:
        self.f_service = first_service
        self.s_service = second_service


class UsersIntegration(BaseIntegration):
    async def update_user_name(self, data: BaseModel):
        async with asyncio.Lock():
            # pyrefly: ignore [missing-attribute]
            model = AuthEntity(user_id=data.user_id)
            # pyrefly: ignore [missing-attribute]
            await self.f_service.authentication_with_password(model=model, password=data.user_password)
            return await self.s_service.update_user_name(data)

    async def update_user_class(self, data: BaseModel, user: BaseModel):
        async with asyncio.Lock():
            # pyrefly: ignore [missing-attribute]
            await self.s_service.get_class_by_user_id(class_id=data.class_id)
            # pyrefly: ignore [missing-attribute]
            await self.f_service.check_admin_status(user_status=user.user_status)
            user = await self.f_service.update_user_class(data=data, user=user)
            return user

    async def add_class(self, user_status, **data):
        await self.f_service.check_admin_status(user_status=user_status)
        return await self.s_service.add_class(**data)



