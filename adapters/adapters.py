import asyncio
import datetime
from pathlib import Path
from uuid import uuid7

from aiogram import Bot
from aiogram.types import FSInputFile
from pydantic import BaseModel
from src.analysis.dsl.generator import generate_config
from src.analysis.dsl.migrations.run import run
from services.auth import AuthService
from src.databace import async_session_maker
from src.dto.users import UserLoginDTO
from src.services import utils
from src.services.classes import ClassesService
from src.services.users import UsersService
from src.uow import UnitOfWork


class BotAdapter:
    def __init__(self, bot: Bot) -> None:
        self.bot = bot

    async def alert_exception(
        self, error_text: str, detail_error: str, chat_id: str = "-5240045503",
    ) -> None:
        message = f"""📣 Обратите внимание и проверьте логи 📣\n
        Время:{datetime.datetime.now()}\n{error_text}\n{detail_error}"""
        await self.bot.send_message(text=message, chat_id=chat_id)

    async def send_some_document(
        self, document_path: str, caption: str, chat_id: str = "-5240045503",
    ) -> None:
        path_file = Path(__file__).parent.parent
        file_to_send = FSInputFile(path_file / document_path)
        await self.bot.send_document(chat_id=chat_id, document=file_to_send, caption=caption)


class CLIContext(BaseModel):
    name:str
    password:str
    u_id:str

class CLIAdapter:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow
        
    async def add_user(self,name:str,password:str,status:str) -> CLIContext:
        auth = AuthService(self.uow)
        reg_model = UserLoginDTO(user_name=name, user_password=password)
        user_id = str(uuid7())
        await auth.register_user(reg_model,user_status=status,user_id=user_id)
        return CLIContext(name=name, password=password,u_id=user_id)

    @utils.exc_handler(handler=utils.ExceptionMainCommand(return_value=False),error=Exception)
    async def delete_user(self,u_id:str) -> bool:
        users = UsersService(self.uow)
        await users.delete_profile(user_id=u_id)
        return True

    @utils.exc_handler(handler=utils.ExceptionMainCommand(return_value=False),error=Exception)
    async def add_class(self,**data) -> bool:
        classes = ClassesService(self.uow)
        await classes.add_class(**data)
        return True

    @utils.exc_handler(handler=utils.ExceptionMainCommand(return_value=False),error=Exception)
    async def delete_class(self,class_id:str) -> bool:
        classes = ClassesService(self.uow)
        await classes.delete_class(class_id=class_id)
        return True

    async def create_migration_config(self,path):
        generate_config(path)
        return True

    async def autogenerate(self,path,name):
        run(migrations_path=path,name=name)
        return True

async def cli_uow():
    async with UnitOfWork(async_session_maker) as uow:
        return CLIAdapter(uow=uow)

cli_adapter = asyncio.run(cli_uow())
