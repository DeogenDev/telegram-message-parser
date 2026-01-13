"""Очередь"""

from .sync_queue import MessageQueue
from .consumer import Consumer

__all__ = ("MessageQueue", "Consumer")
