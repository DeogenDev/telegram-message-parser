""""""

import asyncio


class MessageQueue:
    def __init__(self):
        self._queue = asyncio.Queue()

    async def get(self):
        return await self._queue.get()

    def put_nowait(self, item):
        self._queue.put_nowait(item)
        print("Message added to queue")

    def task_done(self):
        self._queue.task_done()
