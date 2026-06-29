from src.dto.classes import GetStudentsEntity
from src.mappers.mappers import ClassesDataMapper
from src.models.classes import Class
from src.models.users import User
from src.repositories.base import BaseRepository
from src.repositories.utils import get_filtered_class_users


class ClassesRepository(BaseRepository):
    mapper = ClassesDataMapper
    model = Class

    async def get_all_with_status_filter(self, class_id: str, need_status: list[str]):
        # query = (
        #     select(
        #         self.model.class_name,
        #         UsersORM.user_name
        #     )
        #     .join(UsersORM,
        #           and_(UsersORM.class_id == self.model.class_id,
        #           UsersORM.user_status.in_(need_status)))
        #     .where(self.model.class_id == class_id)
        # )

        query = get_filtered_class_users(
            class_id=class_id, filter=User.user_status.in_(need_status),
        )

        print(query)

        res = await self.session.execute(query)
        models = res.mappings().all()

        if models is None:
            return None
        return [GetStudentsEntity(**model) for model in models]
