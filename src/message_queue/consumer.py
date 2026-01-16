"""Потребитель очереди."""

import asyncio


from src.bot import WorkBot
from .sync_queue import MessageQueue


from src.utils import Similarity


class Consumer:
    def __init__(
        self,
        work_bot: WorkBot,
        similarity_client: Similarity,
        message_queue: MessageQueue,
    ):
        self.work_bot = work_bot
        self.similarity_client = similarity_client
        self.message_queue = message_queue

    async def run_consumer(self, shutdown_event: asyncio.Event):
        print("Consumer started")

        loop = asyncio.get_running_loop()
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
                    scope = await loop.run_in_executor(
                        None,
                        self.similarity_client.get_scope,
                        msg.text,
                    )
                    print(f"Scope: {scope}")
                    # if scope and max(scope[:4]) > 0.5:
                    await self.work_bot.send_to_admin(msg)
                finally:
                    self.message_queue.task_done()

            print("Consumer stopped")

        except asyncio.CancelledError:
            print("Consumer cancelled")
            raise
