import uuid

from pydantic import BaseModel

from dto.ads import AdsEntity, AdsGetChecker
from src.core.execeptions import NotFound, NotPermissions
from src.services.base import BaseService


class AdsService(BaseService):
    async def add_news(self, data: BaseModel, author_id: str,class_id: str | None = None,
                       school_id: str | None = None):
        users = await self.uow.ads.filter_users_by_status(
            class_id=class_id, user_id=author_id,
            status=["teacher", "admin_of_school"],school_id=school_id,
        )
        if users is None:
            raise NotPermissions
        for user in users:
            if user.user_id != author_id: #type:ignore
                raise NotPermissions
        uuid_add = str(uuid.uuid4())
        added_news = await self.uow.ads.add_data(
            **data.model_dump(), ad_class_id=class_id, ad_uuid=uuid_add, ad_author_id=author_id,
        )
        await self.uow.commit()
        return added_news




