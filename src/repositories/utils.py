from sqlalchemy import and_, select

from src.models.classes import Class
from src.models.users import User


def get_filtered_class_users(class_id: str, filter, user_id: str | None = None):
    select_and_join_query = select(Class.class_name, User.user_name).join(
        User, and_(User.class_id == Class.class_id, filter),
    )
    if user_id is not None:
        select_and_join_query = select_and_join_query.where(
            and_(Class.class_id == class_id, User.user_id == user_id),
        )

    return select_and_join_query
