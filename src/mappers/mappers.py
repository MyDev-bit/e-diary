from src.mappers.base import DataMapper
from src.dto.ads import AdsEntity
from src.dto.analysis import AnalysisModel
from src.dto.classes import ClassesEntity
from src.dto.likes import LikesEntity
from src.dto.notification import NotificationsEntity
from src.dto.schools import SchoolsEntity
from src.dto.sessions import SessionEntity
from src.dto.users import UserEntity


class UsersDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = UserEntity


class SessionsDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = SessionEntity


class ClassesDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = ClassesEntity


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

class SchoolsDataMapper(DataMapper):
    # pyrefly: ignore [bad-assignment]
    schema = SchoolsEntity
