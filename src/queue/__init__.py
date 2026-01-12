"""Очередь"""

from .sync_queue import dequeue, enqueue
from .consumer import run_consumer

__all__ = ("dequeue", "enqueue", "run_consumer")
