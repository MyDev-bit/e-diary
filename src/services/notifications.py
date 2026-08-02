from src.services import utils
from src.services.base import BaseService


class NotificationService(BaseService):
    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def read_notif(self, user_id):
        notifications = await self.uow.notifications.get_data_by_filters(
            notification_user_uuid=user_id,
        )
        return notifications

    # pyrefly: ignore [missing-attribute]
    @utils.operational_exc_handler()
    @utils.none_exc_handler()
    async def add_notif(self, **data):
        new_notification = await self.uow.notifications.add_data(**data)
        await self.uow.commit()
        return new_notification
