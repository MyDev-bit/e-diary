from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

# pyrefly: ignore [missing-import]
from src.core.databace import Base


class Like(Base):
    __tablename__ = "likes"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.user_id"), nullable=True)
    post_id: Mapped[str] = mapped_column(ForeignKey("ads.ad_uuid"), unique=True, nullable=True)
    like_count: Mapped[int]
