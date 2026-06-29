import datetime
from pathlib import Path

from aiogram import Bot
from aiogram.types import FSInputFile


class BotAdapter:
    def __init__(self, bot: Bot):
        self.bot = bot

    async def alert_exception(
        self, error_text: str, detail_error: str, chat_id: str = "-5240045503",
    ):
        message = f"""📣 Обратите внимание и проверьте логи 📣\n
        Время:{datetime.datetime.now()}\n{error_text}\n{detail_error}"""
        await self.bot.send_message(text=message, chat_id=chat_id)

    async def send_some_document(
        self, document_path: str, caption: str, chat_id: str = "-5240045503",
    ):
        path_file = Path(__file__).parent.parent
        file_to_send = FSInputFile(path_file / document_path)
        await self.bot.send_document(chat_id=chat_id, document=file_to_send, caption=caption)
