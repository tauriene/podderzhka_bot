from aiogram import Bot
from aiogram.types import BotCommand


async def set_bot_commands(bot: Bot):
    main_menu_commands = [
        BotCommand(command="/start", description="🏠 Главное меню"),
        BotCommand(command="/form", description="📝 Оставить заявку"),
        BotCommand(command="/list", description="📋 Список заявок"),
    ]
    await bot.set_my_commands(main_menu_commands)
