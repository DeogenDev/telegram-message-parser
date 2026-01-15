"""Потребитель очереди."""

import asyncio

from src.bot import WorkBot
from .sync_queue import MessageQueue


from src.utils import Similarity


class Consumer:
    def __init__(
        self, work_bot: WorkBot, similarity: Similarity, message_queue: MessageQueue
    ):
        self.work_bot = work_bot
        self.similarity = similarity
        self.message_queue = message_queue

    async def run_consumer(self, shutdown_event: asyncio.Event):
        print("Consumer started")
        print("Consumer queue id:", id(self.message_queue))

        try:
            while not shutdown_event.is_set():
                print("Consumer waiting")

                try:
                    msg = await asyncio.wait_for(
                        self.message_queue.get(),
                        timeout=1.0,
                    )
                except asyncio.TimeoutError:
                    continue

                print("Consumer got message")
                try:
                    print("Consumer send message")
                    await self.work_bot.send_to_admin(msg)
                finally:
                    self.message_queue.task_done()

            print("Consumer stopped")

        except asyncio.CancelledError:
            print("Consumer cancelled")
            raise
