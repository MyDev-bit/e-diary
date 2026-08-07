from sqlalchemy import and_, select

from src.modules.schools.model import School
from src.modules.classes.model import Class
from src.modules.users.model import User


def get_filtered_class_users(filter,class_id: str | None = None, user_id: str | None = None,school_id: str | None = None):
    select_and_join_query = select(Class.class_name, User.user_name).join(
        User, and_(User.class_id == Class.class_id, filter),
    )
    if user_id is not None and class_id is not None:
        select_and_join_query = select_and_join_query.where(
            and_(Class.class_id == class_id, User.user_id == user_id),
        )
    if school_id is not None and user_id is None and class_id is None:
        select_and_join_query = select_and_join_query.where(
            and_(School.school_id == school_id),
        )

    return select_and_join_query
