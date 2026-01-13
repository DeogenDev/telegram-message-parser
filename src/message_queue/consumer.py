"""Потребитель очереди."""

import asyncio
import queue

from .sync_queue import MessageQueue


from src.utils import Similarity


class Consumer:
    def __init__(self, client, similarity: Similarity, message_queue: MessageQueue):
        self.user_bot = client
        self.similarity = similarity
        self.message_queue = message_queue

    async def run_consumer(self):
        print("Consumer started")
        print("Consumer queue id:", id(self.message_queue))
        try:
            while True:
                print("Consumer waiting")
                msg = await self.message_queue.get()
                print("Consumer got message")
                try:
                    print("Consumer send message")
                    await self.user_bot.forward_to_bot(msg.id, msg.chat)
                    asyncio.sleep(2)
                finally:
                    self.message_queue.task_done()

        except asyncio.CancelledError:
            print("Consumer cancelled")
            raise
