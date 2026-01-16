"""Клиент юзер-аккаунта."""

import asyncio
from telethon import TelegramClient, events
from telethon.tl.types import (
    Message,
    PeerChannel,
    KeyboardButtonUrl,
)

from src.message_queue import MessageQueue
from src.models import MessageEnqueue


class Client:
    def __init__(
        self,
        api_id: int,
        api_hash: str,
        forward_bot_name: str,
        message_queue: MessageQueue,
        shutdown_event: asyncio.Event,
    ):
        self._client = TelegramClient("storage/python_user", api_id, api_hash)
        self.message_queue = message_queue
        self._forward_bot_name = forward_bot_name
        self._shutdown_event = shutdown_event

    async def on_message_group(self, event: events.NewMessage.Event):
        if self._shutdown_event.is_set():
            return

        if not event.is_group:
            return
        event.message
        msg = await self._build_message(event.message)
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

    async def _build_message(self, message: Message) -> MessageEnqueue:
        sender = await message.get_sender()
        message.reply_markup
        urls = self.get_all_urls(message.reply_markup)
        text = message.message
        if urls:
            text += "\n\n Связанные ссылки:\n===============\n"
            text += "\n".join(urls)
        return MessageEnqueue(
            id=message.id,
            text=text,
            sender=sender.username if sender.username else None,
            chat=message.peer_id,
        )

    def get_all_urls(self, reply_markup):
        urls = []
        if not reply_markup or not reply_markup.rows:
            return urls

        for row in reply_markup.rows:
            print("Row buttons", row)
            for button in row.buttons:
                print("Button", button)
                if isinstance(button, KeyboardButtonUrl):
                    print("Button url", button.url)
                    urls.append(button.url)

        return urls

    async def run(self):
        print("Client started")

        async with self._client:
            print("Client connected")
            self.add_handlers()

            while not self._shutdown_event.is_set():
                await asyncio.sleep(0.5)

            print("Client shutdown requested")
