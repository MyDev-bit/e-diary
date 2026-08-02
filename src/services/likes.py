from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from src.services import utils
from src.services.base import BaseService
from src.services.utils import ExceptionMainCommand


class LikesService(BaseService):
    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def get_likes(self, **filters):
        like_entity = await self.uow.likes.get_data_by_filters(**filters)
        return like_entity

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.exc_handler(
        IntegrityError,
        ExceptionMainCommand(
            exc=HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Попробуйте снова"),
        ),
    )
    async def add_like(self, ad_id: str, **data):
        new_like = await self.uow.likes.add_data(post_id=ad_id, **data)
        await self.uow.commit()
        return new_like
