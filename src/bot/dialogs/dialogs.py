from aiogram.fsm.state import State, StatesGroup
from aiogram_dialog import Window, Dialog
from aiogram_dialog.widgets.text import Const, Format
from aiogram_dialog.widgets.kbd import Button, Next, Select, Group
from aiogram_dialog.widgets.input import TextInput

from src.bot.dialogs.getters import get_reasons, get_form_data
from src.bot.dialogs.handlers import on_reason_selected, on_finish, on_cancel, go_back


class FormSG(StatesGroup):
    start = State()
    name = State()
    city = State()
    reason = State()
    description = State()
    result = State()


cancel_button = Button(Const("❌ Отмена"), id="cancel", on_click=on_cancel)
back_button = Button(Const("◀️ Назад"), id="back", on_click=go_back)

form_dialog = Dialog(
    Window(
        Const(
            "📄 <b>Обращение в поддержку</b>\n\n"
            "Вы можете оставить заявку, и наша команда свяжется с вами.\n\n"
            "Нажмите «Начать», чтобы продолжить."
        ),
        Next(Const("Начать"), id="start"),
        cancel_button,
        state=FormSG.start,
    ),
    Window(
        Const(
            "👤 <b>Ваше имя</b>\n\n" "Пожалуйста, укажите, как к вам можно обращаться."
        ),
        TextInput(id="name", on_success=Next()),
        back_button,
        cancel_button,
        state=FormSG.name,
    ),
    Window(
        Const("🌍 <b>Ваш город</b>\n\n" "Это поможет нам быстрее обработать заявку."),
        TextInput(id="city", on_success=Next()),
        back_button,
        cancel_button,
        state=FormSG.city,
    ),
    Window(
        Const("📌 <b>Тема обращения</b>\n\n" "Выберите наиболее подходящий вариант:"),
        Group(
            Select(
                Format("{item}"),
                id="reasons",
                item_id_getter=lambda x: x,
                items="reasons",
                on_click=on_reason_selected,
            ),
            back_button,
            cancel_button,
            width=1,
        ),
        state=FormSG.reason,
        getter=get_reasons,
    ),
    Window(
        Const(
            "✍️ <b>Опишите ваш вопрос</b>\n\n"
            "Пожалуйста, кратко опишите суть обращения.\n"
            "Это поможет нам быстрее вам помочь."
        ),
        TextInput(id="description", on_success=Next()),
        back_button,
        cancel_button,
        state=FormSG.description,
    ),
    Window(
        Format(
            "📋 <b>Проверьте данные заявки</b>\n\n"
            "👤 <b>Имя:</b> {name}\n"
            "🌍 <b>Город:</b> {city}\n"
            "📌 <b>Тема:</b> {reason}\n"
            "✍️ <b>Описание:</b> {description}\n\n"
            "Если всё верно — нажмите «Отправить»."
        ),
        Button(Const("✏️ Изменить"), id="edit", on_click=go_back),
        Button(Const("✅ Отправить"), id="finish", on_click=on_finish),
        state=FormSG.result,
        getter=get_form_data,
    ),
)
