from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message


class GoogleSheetsMiddleware(BaseMiddleware):
    def __init__(self, gs):
        self.gs = gs

    async def __call__(
        self,
        handler: Callable[[Message, dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: dict[str, Any],
    ) -> Any:
        data["gs"] = self.gs
        return await handler(event, data)
