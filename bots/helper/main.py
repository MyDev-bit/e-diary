import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command,CommandObject
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message

from adapters.adapters import db_adapter
from bots.helper.config import settings

bot = Bot(settings.BOT_TOKEN)
dp = Dispatcher()



class LoginState(StatesGroup):
    token = State()

class SupportState(StatesGroup):
    support = State()



@dp.message(Command("run"))
async def question(message: Message,state:FSMContext) -> None:
    await state.set_state(LoginState.token)
    await message.answer("Введите токен доступа\n"
                         "Токен доступа можно сгенерировать тут:")




async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
