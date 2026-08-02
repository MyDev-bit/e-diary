# pyrefly: ignore [missing-import]
from adapters.adapters import BotAdapter
from bot.main import bot

bot_adapter = BotAdapter(bot=bot)
