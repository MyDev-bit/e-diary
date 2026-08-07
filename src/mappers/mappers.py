from src.dto.ads import AdsEntity
from src.dto.analysis import AnalysisModel
from src.dto.likes import LikesEntity
from src.modules.marks.dto import MarksEntity
from src.dto.notification import NotificationsEntity
from src.dto.sessions import SessionEntity
from src.modules.users.dto import UserEntity
from src.mappers.base import DataMapper


class UsersDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = UserEntity


class SessionsDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = SessionEntity




class AdsDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = AdsEntity


class LikesDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = LikesEntity


class NotificationDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = NotificationsEntity


class AnalysisDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = AnalysisModel


class MarksDataMapper(DataMapper):
    schema = MarksEntity
