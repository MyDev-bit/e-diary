# pyrefly: ignore [missing-import]
from adapters.adapters import BotAdapter
from bots.bot.main import bot

bot_adapter = BotAdapter(bot=bot)
