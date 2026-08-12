import asyncio
import datetime
import sys
from collections.abc import AsyncGenerator
from pathlib import Path
from typing import Any

from src.models.clickhouse.models import metadata

if sys.version_info < (3, 14):
    from uuid_utils import uuid7
else:
    from uuid import uuid7
from aiogram import Bot
from aiogram.types import FSInputFile
from pydantic import BaseModel
from src.modules.users.dto import UserLoginDTO
from src.modules.classes.service import ClassesService
from src.modules.users.service import UsersService

# pyrefly: ignore [missing-import]
from databace import async_session_maker
from src.analysis.dsl.builder.tables.databases import add_database

# pyrefly: ignore [missing-import]
from src.analysis.dsl.generator import generate_config

# pyrefly: ignore [missing-import]
from src.analysis.dsl.migrations.run import run
from src.services import utils
from src.services.auth import AuthService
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
    def __init__(self, get_uow: AsyncGenerator[UnitOfWork, Any]) -> None:
        self.get_uow = get_uow

    async def run(self):
        # pyrefly: ignore [not-callable]
        async for client in self.get_uow():
            self.uow = client
        return self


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

    @utils.exc_handler(handler=utils.ExceptionMainCommand(return_value=False),
                       error=Exception)
    async def delete_class(self,class_id:str) -> bool:
        classes = ClassesService(self.uow)
        await classes.delete_class(class_id=class_id)
        return True

    async def create_migration_config(self,path) -> bool:
        generate_config(path)
        return True

    async def autogenerate(self,path,name) -> bool:
        run(migrations_path=path,name=name)
        return True

    async def add_database(self,db_name) -> None:
        metadata.run(add_database(db_name))


class DBAdapter:
    def __init__(self,uow) -> None:
        self.get_uow= uow

    async def add(self,**data):
        async for db in self.get_uow():
            await db.questions.add(**data)


async def cli_uow():
    async with UnitOfWork(async_session_maker) as uow:
        yield uow

# pyrefly: ignore [bad-argument-type]
cli_adapter = asyncio.run(CLIAdapter(cli_uow).run())
db_adapter = DBAdapter(cli_uow)