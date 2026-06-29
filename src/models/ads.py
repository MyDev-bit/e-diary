from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from src.databace import Base


class Ad(Base):
    __tablename__ = "ads"
    ad_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    ad_uuid: Mapped[str] = mapped_column(unique=True)
    ad_text: Mapped[str] = mapped_column(String(500))
    ad_author_id: Mapped[str] = mapped_column(ForeignKey("users.user_id"), nullable=True)
    ad_class_id: Mapped[str] = mapped_column(ForeignKey("classes.class_id"), nullable=True)
