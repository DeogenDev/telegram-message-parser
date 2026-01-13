"""Клиент юзер-аккаунта."""

from telethon import TelegramClient, events
from telethon.tl.types import Message, PeerChannel

from src.message_queue import MessageQueue
from src.models import MessageEnqueue


class Client:
    def __init__(
        self,
        api_id: int,
        api_hash: str,
        forward_bot_name: str,
        message_queue: MessageQueue,
    ):
        self._client = TelegramClient("storage/python_user", api_id, api_hash)
        self.message_queue = message_queue
        self._forward_bot_name = forward_bot_name

    async def on_message_group(self, event: events.NewMessage.Event):
        if not event.is_group:
            return
        msg = self._build_message(event.message)
        print("Producer queue id:", id(self.message_queue))
        self.message_queue.put_nowait(msg)

    async def forward_to_bot(self, message_id: int, from_peer: PeerChannel):
        print("Forward message to bot function!")
        print(
            f"Forwarding message {message_id} from {from_peer} to {self._forward_bot_name}"
        )
        await self._client.forward_messages(
            entity=self._forward_bot_name,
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

    async def run(self):
        print("Client started")
        async with self._client:
            print("Client connected")
            self.add_handlers()
            await self._client.run_until_disconnected()
