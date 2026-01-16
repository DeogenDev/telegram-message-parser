"""Потребитель очереди."""

from __future__ import annotations

import asyncio
import logging
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.bot import WorkBot
    from src.models import MessageEnqueue
    from src.utils import Similarity

    from .sync_queue import MessageQueue

logger = logging.getLogger(__name__)


class Consumer:
    """Потребитель очереди сообщений."""

    def __init__(
        self,
        work_bot: WorkBot,
        similarity_client: Similarity,
        message_queue: MessageQueue,
    ) -> None:
        """Инициализация потребителя очереди сообщений."""
        self.work_bot = work_bot
        self.similarity_client = similarity_client
        self.message_queue = message_queue

    async def _process_message(self, msg: MessageEnqueue) -> None:
        """Обрабатывает сообщение из очереди."""
        if msg.text is None:
            logger.warning("Message text is None")
            return

        logger.debug("Message text: %s", msg.text)

        try:
            loop = asyncio.get_running_loop()

            try:
                scope: list[float] = await asyncio.wait_for(
                    loop.run_in_executor(
                        None,
                        self.similarity_client.get_scope,
                        msg.text,
                    ),
                    timeout=5,
                )
            except TimeoutError:
                logger.warning("Scope timeout")
                return

            if scope is None:
                logger.warning("Scope result is None")
                return

            logger.debug("Scope результат: %s", scope)

            # if scope and max(scope[:4]) > 0.5:
            await self.work_bot.send_to_admin(msg)

        except Exception:
            logger.exception("Error processing message")

    async def run_consumer(self, shutdown_event: asyncio.Event) -> None:
        """Запускает обработку очереди."""
        logger.info("Consumer started")

        try:
            while not shutdown_event.is_set():
                msg = None

                logger.debug("Waiting message from queue")

                try:
                    msg = await asyncio.wait_for(
                        self.message_queue.get(),
                        timeout=1.0,
                    )

                    await self._process_message(msg)

                except TimeoutError:
                    continue

                except Exception:
                    logger.exception("Error in consumer loop")

                finally:
                    if msg is not None:
                        self.message_queue.task_done()

        except asyncio.CancelledError:
            logger.info("Consumer cancelled")
            raise

        finally:
            logger.info("Consumer done")
