import uuid

from pydantic import BaseModel

from dto.ads import AdsEntity, AdsGetChecker
from src.exceptions import NotFound, NotPermissions
from src.services.base import BaseService


class AdsService(BaseService):
    async def add_news(self, data: BaseModel, author_id: str,class_id: str | None = None,
                       school_id: str | None = None):
        users = await self.uow.ads.filter_users_by_status(
            # pyrefly: ignore [bad-argument-type]
            class_id=class_id, user_id=author_id,
            # pyrefly: ignore [unexpected-keyword]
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

    async def get_news(self, class_id: str | None = None,school_id:str | None = None) -> AdsEntity:
        item = AdsGetChecker(ad_class_id=class_id, ad_school_id=school_id)
        news = await self.uow.ads.get_data_by_filters(**item.model_dump(exclude_unset=True))
        if news is None:
            raise NotFound
        # pyrefly: ignore [bad-return]
        return news

    async def get_certain_news(self, class_id: str, ad_id: str):
        news = await self.uow.ads.get_item_by_filter(ad_class_id=class_id, ad_uuid=ad_id)
        if news is None:
            raise NotFound
        return news
