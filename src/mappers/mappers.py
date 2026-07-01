from src.dto.ads import AdsEntity
from src.dto.analysis import AnalysisModel
from src.dto.classes import ClassesEntity
from src.dto.likes import LikesEntity
from src.dto.notification import NotificationsEntity
from src.dto.schools import SchoolsEntity
from src.dto.sessions import SessionEntity
from src.dto.users import UserEntity
from src.mappers.base import DataMapper


class UsersDataMapper(DataMapper):
    schema = UserEntity


class SessionsDataMapper(DataMapper):
    schema = SessionEntity


class ClassesDataMapper(DataMapper):
    schema = ClassesEntity


class AdsDataMapper(DataMapper):
    schema = AdsEntity


class LikesDataMapper(DataMapper):
    schema = LikesEntity


class NotificationDataMapper(DataMapper):
    schema = NotificationsEntity


class AnalysisDataMapper(DataMapper):
    schema = AnalysisModel

class SchoolsDataMapper(DataMapper):
    schema = SchoolsEntity