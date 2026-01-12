"""Потребитель очереди."""

from .sync_queue import dequeue
from utils import python_similarity
from parser.client import Client


class Consumer:
    def __init__(self, client: Client):
        self.user_bot = client

    async def run_consumer(self):
        while True:
            msg = dequeue()
            scope = python_similarity.get_scope(msg.text)
            for sc in scope:
                if sc > 0.5:
                    await self.user_bot.forward_to_bot(msg.id, msg.sender)
                    return
