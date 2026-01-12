"""Клиент юзер-аккаунта."""

from telethon import TelegramClient, events
from telethon.tl.types import Message, PeerChannel

from ..queue import enqueue
from models import MessageEnqueue


class Client:
    def __init__(self, api_id: int, api_hash: str, forward_bot_id: str):
        self._client = TelegramClient("python_user", api_id, api_hash)
        self._add_to_queue = enqueue
        self._forward_bot_id = forward_bot_id

    async def on_message_group(self, event: events.NewMessage.Event):
        if not event.is_group:
            return
        msg = self._build_message(event.message)
        self._add_to_queue(msg)

    async def forward_to_bot(self, message_id: int, from_peer: PeerChannel):
        await self._client.forward_messages(
            entity=self._forward_bot_id,
            messages=message_id,
            from_peer=from_peer,
        )

    def add_handlers(self):
        self._client.add_event_handler(self.on_message_group, events.NewMessage)

    @staticmethod
    def _build_message(message: Message):
        return MessageEnqueue(
            id=message.id,
            text=message.message,
            sender=message.from_id,
            chat=message.peer_id,
        )

    def run(self):
        with self._client:
            self._client.run_until_disconnected()
