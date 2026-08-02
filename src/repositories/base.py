from pydantic import BaseModel
from sqlalchemy import delete, insert, select, text, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.mappers.base import DataMapper

# pyrefly: ignore [missing-import]
from src.core.databace import Base


class BaseRepository:
    model: type[Base]
    mapper: type[DataMapper]

    def __init__(self, session) -> None:
        self.session: AsyncSession = session

    async def ping(self) -> None:
        await self.session.execute(text("SELECT 1"))

    async def add_data(self, **data):
        stmt = insert(self.model).values(**data).returning(self.model)
        res = await self.session.execute(stmt)
        model = res.scalar_one_or_none()
        if model is None:
            return None
        return self.mapper.to_domain_entity(model=model)

    async def get_data_by_filters(self, **filter_by):
        query = select(self.model).filter_by(**filter_by)
        res = await self.session.execute(query)
        models = res.scalars().all()
        if models is None:
            return None
        return [self.mapper.to_domain_entity(model) for model in models]

    async def get_item_by_filter(self, **filter):
        query = select(self.model).filter_by(**filter)

        res = await self.session.execute(query)
        model = res.scalar_one_or_none()
        if model is None:
            return None
        return self.mapper.to_domain_entity(model)

    async def update_data(self, data: BaseModel, exclude_unset: bool = False, **filters):
        stmt = (
            update(self.model)
            .filter_by(**filters)
            .values(**data.model_dump(exclude_unset=exclude_unset))
            .returning(self.model)
        )
        res = await self.session.execute(stmt)
        model = res.scalar_one_or_none()
        if model is None:
            return None
        return self.mapper.to_domain_entity(model)

    async def delete_entity(self, **filters):
        stmt = delete(self.model).filter_by(**filters).returning(self.model)
        res = await self.session.execute(stmt)
        model = res.scalar_one_or_none()
        if model is None:
            return None
        return self.mapper.to_domain_entity(model)

    async def get_all(self):
        query = select(self.model)
        res = await self.session.execute(query)
        models = res.scalars().all()
        if models is None:
            return None
        return [self.mapper.to_domain_entity(model) for model in models]

