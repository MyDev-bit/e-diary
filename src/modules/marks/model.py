from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from databace import Base


class Marks(Base):
    __tablename__ = "marks"
    id:Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    mark_id:Mapped[str]
    user_id:Mapped[str] = mapped_column(ForeignKey("users.user_id"), nullable=True)
    mark:Mapped[int] = mapped_column()
    class_id:Mapped[str] = mapped_column(ForeignKey("classes.class_id"),nullable=True)
    school_id:Mapped[str] = mapped_column(ForeignKey("schools.school_id"),nullable=True)
