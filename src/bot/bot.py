"""Телеграм бот."""

import asyncio

from aiogram import Bot, Dispatcher
from src.models import MessageEnqueue
from .keyboards import correction_keyboard
from .handlers import router as correction_router


class WorkBot:
    def __init__(self, token: str, forward_channel_id: int, admin_id: int) -> None:
        self.bot = Bot(token)
        self.forward_channel_id = forward_channel_id
        self.admin_id = admin_id
        self.dp = Dispatcher()

    async def send_to_admin(self, msg: MessageEnqueue):
        print("Send message to admin")
        try:
            await self.bot.send_message(
                chat_id=self.admin_id,
                text=self._build_message(msg),
                reply_markup=correction_keyboard,
            )
        except Exception as e:
            print(e)

    async def start(self, shutdown_event: asyncio.Event):
        print("Bot started")
        try:
            self.dp.include_router(correction_router)
            await self.dp.start_polling(self.bot)
        finally:
            shutdown_event.set()

    def _build_message(self, msg: MessageEnqueue):
        print("Build message")
        return f"{msg.text}\n\nОтправитель: @{msg.sender}"
