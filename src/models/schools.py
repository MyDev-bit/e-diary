from sqlalchemy.orm import Mapped, mapped_column

# pyrefly: ignore [missing-import]
from src.core.databace import Base


class School(Base):
    __tablename__ = "schools"
    s_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    school_id: Mapped[str] = mapped_column(unique=True,nullable=True)
    school_name: Mapped[str]
    school_description: Mapped[str]
