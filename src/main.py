"""Файл запуска проекта."""

import asyncio

from src.parser import Client
from src.shared import conf
from src.utils import Similarity
from src.message_queue import Consumer, MessageQueue

message_queue = MessageQueue()

python_client = Client(
    api_id=conf.tg_user.api_id,
    api_hash=conf.tg_user.api_hash,
    forward_bot_name=conf.tg_user.forward_bot_name,
    message_queue=message_queue,
)

python_similarity = Similarity(
    storage_name="python",
    model_name="paraphrase-albert-small-v2",
    dtype="int8",
)

python_consumer = Consumer(
    client=python_client,
    similarity=python_similarity,
    message_queue=message_queue,
)


async def main():
    await asyncio.gather(
        python_client.run(),
        python_consumer.run_consumer(),
        return_exceptions=True,
    )


if __name__ == "__main__":
    asyncio.run(main())
