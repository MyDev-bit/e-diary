# pyrefly: ignore [missing-module-attribute]
from src.dto.ads import AdsAddChecker
from src.modules.classes.dto import GetStudentsEntity
from src.mappers.mappers import AdsDataMapper
from src.models.ads import Ad
from src.modules.users.model import User
from src.repositories.base import BaseRepository
from src.repositories.utils import get_filtered_class_users


class AdsRepository(BaseRepository):
    model = Ad
    # pyrefly: ignore [bad-assignment]
    mapper = AdsDataMapper

    async def filter_users_by_status(self,checker:AdsAddChecker) \
            -> list[GetStudentsEntity]:

        filtered_classes = get_filtered_class_users(
            filter=User.user_status.in_(checker.filter_roles_list),
            **checker.model_copy(update={"filter_roles_list":None},deep=True)
            .model_dump(exclude_unset=True)
        )
        res = await self.session.execute(filtered_classes)
        items = res.mappings().all()
        if items is None:
            # pyrefly: ignore [bad-return]
            return None
        # pyrefly: ignore [bad-unpacking, missing-argument]
        return [GetStudentsEntity(**item) for item in items]
