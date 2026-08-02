from src.mappers.mappers import AdsDataMapper

# pyrefly: ignore [missing-module-attribute]
from src.dto.ads import AdsAddChecker
from src.dto.classes import GetStudentsEntity
from src.models.ads import Ad
from src.models.users import User
from src.repositories.base import BaseRepository
from src.repositories.utils import get_filtered_class_users


class AdsRepository(BaseRepository):
    model = Ad
    # pyrefly: ignore [bad-assignment]
    mapper = AdsDataMapper

    async def filter_users_by_status(self, class_id: str,
                                     user_id: str | None,
                                     status: list[str],
                                     school_id: str | None = None) \
            -> list[GetStudentsEntity]:
        checker = AdsAddChecker(class_id=class_id, user_id=user_id,
                                school_id=school_id,filter=User.user_status.in_(status))
        filtered_classes = get_filtered_class_users(
            **checker.model_dump(exclude_unset=True),
        )
        res = await self.session.execute(filtered_classes)
        items = res.mappings().all()
        if items is None:
            # pyrefly: ignore [bad-return]
            return None
        # pyrefly: ignore [bad-unpacking, missing-argument]
        return [GetStudentsEntity(**item) for item in items]
