"""Мидлвар для парсера."""

from aiogram import BaseMiddleware
from aiogram.types import Message

from src.shared.config import conf


class AccessParser(BaseMiddleware):
    def __init__(self) -> None:
        self.python_pasrser_id = conf.tg_user.id

    async def __call__(
        self,
        handler,
        data: dict,
        message: Message,
    ) -> None:
        user_id = message.from_user.id

        if user_id == self.python_pasrser_id:
            return await handler(data, message)
        return None
