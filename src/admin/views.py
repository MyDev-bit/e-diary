from sqladmin import ModelView

from src.models import Ad, Class, Like, Notification, School, Session, User


class AdsModel(ModelView, model=Ad):
    name = "Объявление"
    name_plural = "Объявления (news)"
    icon = "fa-solid fa-rectangle-ad"

    column_list = [Ad.ad_id, Ad.ad_author_id, Ad.ad_text, Ad.ad_uuid, Ad.ad_class_id]


class UsersModelView(ModelView, model=User):
    name = "Пользователь"
    name_plural = "Пользователи"
    icon = "fa-solid fa-users"

    column_list = [User.id, User.class_id, User.user_name, User.id]


class SessionsModelView(ModelView, model=Session):
    name = "Сессия"
    name_plural = "Активные сессии"
    icon = "fa-solid fa-key"

    column_list = [Session.id, Session.user_id, Session.user_name, Session.session_id]
    can_delete = False
    can_create = False
    can_edit = False


class ClassesModelView(ModelView, model=Class):
    name = "Класс"
    name_plural = "Школьные классы"
    icon = "fa-solid fa-chalkboard-user"

    column_list = [
        Class.id,
        Class.class_id,
        Class.class_name,
        Class.school_id,
        Class.head_teacher,
        Class.class_letter,
        Class.class_level,
    ]


class SchoolsModelView(ModelView, model=School):
    name = "Школа"
    name_plural = "Школы"
    icon = "fa-solid fa-school"

    column_list = [School.s_id, School.school_name, School.school_description]


class LikesModelView(ModelView, model=Like):
    name = "Лайк"
    name_plural = "Лайки"
    icon = "fa-solid fa-heart"

    column_list = [Like.id, Like.user_id, Like.post_id, Like.like_count]


class NotificationModelView(ModelView, model=Notification):
    name = "Уведомление"
    name_plural = "Уведомления"
    icon = "fa-solid fa-bell"

    column_list = [
        Notification.id,
        Notification.notification_user_uuid,
        Notification.notification_uuid,
        Notification.notification_text,
    ]


def Models():
    return [AdsModel,UsersModelView,SessionsModelView
        ,ClassesModelView,SchoolsModelView,LikesModelView,NotificationModelView]
