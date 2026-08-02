from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.consts import consts

# pyrefly: ignore [missing-import]
from src.core.databace import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_name: Mapped[str] = mapped_column(unique=True)
    user_password: Mapped[str]
    user_status: Mapped[consts.roles] = mapped_column(default="no_register") #type:ignore
    user_id: Mapped[str] = mapped_column(unique=True, nullable=True)
    class_id: Mapped[str] = mapped_column(nullable=True)
    school_id: Mapped[str] = mapped_column(ForeignKey("schools.school_id"),unique=True, nullable=True)

    __table_args__ = (
        CheckConstraint(user_status.in_(consts.SQL_FORMAT), name="check_user_status"),
    )
