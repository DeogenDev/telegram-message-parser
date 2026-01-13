"""Модель телеграм сообщения."""

from pydantic import BaseModel


class MessageEnqueue(BaseModel):
    """Модель телеграм сообщения."""

    id: int
    text: str
    sender: object
    chat: object
