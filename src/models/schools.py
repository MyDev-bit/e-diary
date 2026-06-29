from sqlalchemy.orm import Mapped, mapped_column

from src.databace import Base


class School(Base):
    __tablename__ = "schools"
    s_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    school_id: Mapped[str] = mapped_column(unique=True)
    school_name: Mapped[str]
    school_description: Mapped[str]
