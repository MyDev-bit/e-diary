from sqlalchemy import and_, select

from src.dto.users import UserEntity
from src.mappers.mappers import UsersDataMapper
from src.models.users import User
from src.repositories.base import BaseRepository


class UserRepository(BaseRepository):
    model = User
    # pyrefly: ignore [bad-assignment]
    mapper = UsersDataMapper

    async def get_filtered_staff_of_school(self,
                                           roles:list[str],
                                           school_id:str,
                                           user_id:str | None = None) -> None | list[UserEntity] :
        query = (select(User)
                 .filter(User.user_status.in_(roles)))
        if user_id:
            query = (query.
                     where(
                     # pyrefly: ignore [missing-attribute]
                     and_(User.school_id == school_id,
                                User.user_id == user_id)))
        else:
            query =  (query.where(
                # pyrefly: ignore [missing-attribute]
                User.school_id == school_id,
            ))

        result = await self.session.execute(query)
        models = result.scalars().all()
        if models is None:
            return None
        return self.mapper.to_domain_entity(list(models))
