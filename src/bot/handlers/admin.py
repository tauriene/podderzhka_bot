from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from src.bot.filters import IsAdminFilter
from src.infrastructure.google_sheets import GoogleSheetsClient

router = Router()

# router.message.filter(IsAdminFilter()) # для демонстрации работы бота фильтр отключен


@router.message(Command("list"))
async def cmd_list(msg: Message, gs: GoogleSheetsClient):
    rows = await gs.get_rows()
    msg_text = "📋 <b>Список заявок</b>:\n\n"

    for i, row in enumerate(rows, start=1):
        username = f"@{row[0]}" if row[0] != "-" else "нет юзернейма"
        msg_text += f"{i}. {username} - {row[1]} - {row[2]}\n"

    await msg.answer(msg_text)
    await gs.get_rows()
