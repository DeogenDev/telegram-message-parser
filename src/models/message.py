"""Модель телеграм сообщения."""

from pydantic import BaseModel
from telethon.tl.types import PeerUser, PeerChannel


class MessageEnqueue(BaseModel):
    """Модель телеграм сообщения."""

    id: int
    text: str
    sender: PeerUser
    chat: PeerChannel
