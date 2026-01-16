"""Файл запуска проекта."""

import asyncio
import logging

from src.bot import WorkBot
from src.message_queue import Consumer, MessageQueue
from src.parser import Client
from src.shared import conf
from src.utils import Similarity

logging.getLogger("telethon").setLevel(logging.WARNING)
logging.basicConfig(
    level="DEBUG",
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

message_queue = MessageQueue()
shutdown_event = asyncio.Event()

python_similarity = Similarity(
    storage_name="python",
    model_name="paraphrase-multilingual-MiniLM-L12-v2",
    dtype="fp32",
)

work_bot = WorkBot(
    token=conf.bot.token,
    forward_channel_id=conf.bot.forward_channel_id,
    admin_id=conf.bot.admin_id,
    similarity_client=python_similarity,
)

python_client = Client(
    api_id=conf.tg_user.api_id,
    api_hash=conf.tg_user.api_hash,
    forward_bot_name=conf.tg_user.forward_bot_name,
    message_queue=message_queue,
    shutdown_event=shutdown_event,
)


python_consumer = Consumer(
    work_bot=work_bot,
    similarity_client=python_similarity,
    message_queue=message_queue,
)


async def main() -> None:
    """Функция запуска проекта."""
    client_task = asyncio.create_task(python_client.run())
    consumer_task = asyncio.create_task(python_consumer.run_consumer(shutdown_event))

    try:
        await work_bot.start(shutdown_event)  # 👈 ГЛАВНЫЙ await
    finally:
        shutdown_event.set()

        client_task.cancel()
        consumer_task.cancel()

        await asyncio.gather(
            client_task,
            consumer_task,
            return_exceptions=True,
        )


if __name__ == "__main__":
    asyncio.run(main())
