from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

# pyrefly: ignore [missing-import]
from src.core.databace import Base


class Session(Base):
    __tablename__ = "session"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    session_id: Mapped[str]
    user_name: Mapped[str]
    user_id: Mapped[str] = mapped_column(ForeignKey("users.user_id"), nullable=True)
