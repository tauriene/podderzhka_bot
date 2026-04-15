from aiogram_dialog import DialogManager


async def get_form_data(dialog_manager: DialogManager, **kwargs):
    return {
        "name": dialog_manager.find("name").get_value(),
        "city": dialog_manager.find("city").get_value(),
        "reason": dialog_manager.dialog_data.get("reason"),
        "description": dialog_manager.find("description").get_value(),
    }


async def get_reasons(**kwargs):
    reasons = [
        "💼 Работа",
        "🤝 Сотрудничество",
        "❓ Вопрос",
        "🛠 Поддержка",
    ]
    return {"reasons": reasons}
