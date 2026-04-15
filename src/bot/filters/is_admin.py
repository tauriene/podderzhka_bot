from aiogram.filters import Filter
from aiogram.types import Message

from src.bot.utils.admins import get_admins_list


class IsAdminFilter(Filter):
    async def __call__(self, message: Message) -> bool:
        admins = get_admins_list()
        return message.from_user.id in admins
