from aiogram.types import CallbackQuery
from aiogram_dialog import DialogManager

from src.infrastructure.google_sheets import GoogleSheetsClient


async def on_reason_selected(callback, widget, manager: DialogManager, item: str):
    manager.dialog_data["reason"] = item.split(" ", 1)[-1]
    await manager.next()


async def on_cancel(callback: CallbackQuery, button, dialog_manager: DialogManager):
    await dialog_manager.done()
    await callback.message.edit_text(
        "❌ Заявка отменена.\n\nВы можете начать заново с помощью команды /form"
    )


async def on_finish(callback: CallbackQuery, button, dialog_manager: DialogManager):
    name = dialog_manager.find("name").get_value()
    city = dialog_manager.find("city").get_value()
    reason = dialog_manager.dialog_data.get("reason")
    description = dialog_manager.find("description").get_value()

    gs: GoogleSheetsClient = dialog_manager.middleware_data.get("gs")

    await gs.write_row(
        [callback.from_user.username or "-", name, city, reason, description]
    )

    await dialog_manager.done()
    await callback.message.edit_text(
        "✅ <b>Заявка успешно отправлена!</b>\n\n"
        "Спасибо за обращение 🙌\n"
        "Наша команда рассмотрит вашу заявку и свяжется с вами в ближайшее время."
    )


async def go_back(callback, button, dialog_manager: DialogManager):
    await dialog_manager.back()
