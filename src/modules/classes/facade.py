from src.modules.users.service import UsersService
from src.modules.classes.service import ClassesService
from uow import UnitOfWork


class BaseFacade:
    def __init__(self,uow:UnitOfWork):
        self.uow = uow

class AddClassFacade(BaseFacade):
    async def run(self,user_status,data):
        users = UsersService(self.uow)
        classes = ClassesService(self.uow)
        await users.check_admin_status(user_status=user_status)
        return await classes.add_class(**data)

