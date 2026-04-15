import logging
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from src.bot.dialogs import form_dialog
from src.bot.middlewares import GoogleSheetsMiddleware
from src.config import settings
from src.bot.handlers import routers
from aiogram_dialog import setup_dialogs
from src.bot import set_bot_commands
from src.infrastructure.google_sheets import GoogleSheetsClient

logging.basicConfig(level=settings.logging_level, format=settings.logging_format)
logger = logging.getLogger(__name__)


async def main():
    bot = Bot(settings.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    gs = GoogleSheetsClient()
    await gs.setup()

    dp.update.middleware(GoogleSheetsMiddleware(gs))

    dp.include_routers(*routers)
    dp.include_router(form_dialog)

    setup_dialogs(dp)
    await set_bot_commands(bot)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped")
