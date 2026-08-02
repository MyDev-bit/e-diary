from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.consts import consts

# pyrefly: ignore [missing-import]
from src.core.databace import Base


class Class(Base):
    __tablename__ = "classes"
    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    class_id: Mapped[str] = mapped_column(nullable=True, unique=True)
    school_id: Mapped[str] = mapped_column(ForeignKey("schools.school_id"))
    class_name: Mapped[str]
    class_letter: Mapped[consts.letters] = mapped_column(nullable=True) #type:ignore
    class_level: Mapped[consts.levels] = mapped_column(nullable=True)   #type:ignore
    head_teacher: Mapped[str]

    __table_args__ = (
        CheckConstraint(class_letter.in_(consts.SQL_FORMAT_LETTERS), name="check_letter"),
        CheckConstraint(class_level.in_(consts.SQL_FORMAT_LEVEL), name="check_levels"),
    )
