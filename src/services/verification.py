from services.base import BaseService
from src.core.execeptions import NotPermissions, InCorrectCode


class VerificationService(BaseService):
    async def delete_submit(self,correct_user,code):
        code_in_redis = await self.redis.get(f"code::{correct_user.user_id}")

        if code_in_redis is not None:
            raise NotPermissions
        await self.redis.set(f"code::{correct_user.user_id}".encode(), code.encode("utf-8"), exp=60)

    async def confirm_delete(self,correct_user,check_code_dto):
        code = await self.redis.get(f"code::{correct_user.user_id}") or False
        if code is False or check_code_dto.code != code.decode("utf-8"):
            raise InCorrectCode

        await self.redis.delete(f"code::{correct_user.user_id}")
        await self.redis.set(f"{correct_user.user_id}::delete".encode(), b"1", exp=60, nx=True)