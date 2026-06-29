from src.dto.classes import GetStudentsEntity
from src.mappers.mappers import AdsDataMapper
from src.models.ads import Ad
from src.models.users import User
from src.repositories.base import BaseRepository
from src.repositories.utils import get_filtered_class_users


class AdsRepository(BaseRepository):
    model = Ad
    mapper = AdsDataMapper

    async def filter_users_by_status(self, class_id: str, user_id: str | None, status: list[str]):
        filtered_classes = get_filtered_class_users(
            class_id=class_id, user_id=user_id, filter=User.user_status.in_(status),
        )
        res = await self.session.execute(filtered_classes)
        items = res.mappings().all()
        if items is None:
            return None
        return [GetStudentsEntity(**item) for item in items]
