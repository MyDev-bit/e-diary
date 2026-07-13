import uuid

from pydantic import BaseModel

from src.exceptions import NotFound, NotPermissions
from src.services.base import BaseService


class AdsService(BaseService):
    async def add_news(self, data: BaseModel, class_id: str, author_id: str):
        users = await self.uow.ads.filter_users_by_status(
            class_id=class_id, user_id=author_id, status=["teacher", "admin_of_school"],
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

    async def get_news(self, class_id: str):
        news = await self.uow.ads.get_data_by_filters(ad_class_id=class_id)
        if news is None:
            raise NotFound
        return news

    async def get_certain_news(self, class_id: str, ad_id: str):
        news = await self.uow.ads.get_item_by_filter(ad_class_id=class_id, ad_uuid=ad_id)
        if news is None:
            raise NotFound
        return news
