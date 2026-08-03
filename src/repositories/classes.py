from sqlalchemy import select

from src.dto.classes import GetStudentsEntity
from src.mappers.mappers import ClassesDataMapper
from src.models.classes import Class
from src.models.users import User
from src.repositories.base import BaseRepository
from src.repositories.utils import get_filtered_class_users


class ClassesRepository(BaseRepository):
    # pyrefly: ignore [bad-assignment]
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


        res = await self.session.execute(query)
        models = res.mappings().all()

        if models is None:
            return None
        # pyrefly: ignore [bad-unpacking, missing-argument]
        return [GetStudentsEntity(**model) for model in models]

    async def get_paginated_classes(self,per_page = None,page = None):
        query = (select(Class))
        if page is not None:
            offset = 0 if per_page is None else (page - 1) * per_page
            query = (query
                     .limit(page)
                     .offset(offset))

        res = await self.session.execute(query)
        models = res.scalars().all()

        if models is None:
            return None

        return [self.mapper.to_domain_entity(model) for model in models]
