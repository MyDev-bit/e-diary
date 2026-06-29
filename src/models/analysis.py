import datetime

from sqlalchemy.orm import Mapped, mapped_column

from src.databace import Base


class Analysis(Base):
    __tablename__ = "analysis"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    count_people_of_day: Mapped[int]
    actual_date: Mapped[datetime.datetime] = mapped_column(default=datetime.datetime.now)
    analysis_data: Mapped[str] = mapped_column(nullable=True)
