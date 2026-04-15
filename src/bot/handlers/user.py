from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from aiogram_dialog import DialogManager, StartMode

from src.bot.dialogs import FormSG
from src.infrastructure.google_sheets import GoogleSheetsClient

router = Router()


@router.message(CommandStart())
async def cmd_start(msg: Message, gs: GoogleSheetsClient):
    await msg.answer(
        "👋 Здравствуйте!\n\n"
        "Вы обратились в поддержку сервиса.\n"
        "Я помогу вам быстро отправить заявку нашей команде.\n\n"
        "📌 Доступные команды:\n"
        "/form — оставить заявку\n"
        "/list — посмотреть список заявок\n\n"
        "Нажмите /form, чтобы начать."
    )


@router.message(Command("form"))
async def cmd_form(msg: Message, dialog_manager: DialogManager):
    await dialog_manager.start(FormSG.start, mode=StartMode.RESET_STACK)
