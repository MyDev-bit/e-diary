import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

from bot.config import settings

bot = Bot(settings.BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("chat_id"))
async def get_chat_id(message: Message) -> None:
    await message.answer(f"Айди чата: {message.chat.id}")



async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
