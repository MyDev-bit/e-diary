from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

# pyrefly: ignore [missing-import]
from src.core.databace import Base


class Notification(Base):
    __tablename__ = "notifications"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    notification_text: Mapped[str]
    notification_uuid: Mapped[str]
    notification_user_uuid: Mapped[str] = mapped_column(ForeignKey("users.user_id"), nullable=True)
