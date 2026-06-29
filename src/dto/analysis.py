import datetime

from pydantic import BaseModel


class AnalysisModel(BaseModel):
    count_people_of_day: int
    actual_date: datetime.datetime
