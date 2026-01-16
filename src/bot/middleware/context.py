"""Мидлвар для контекста."""

from aiogram import BaseMiddleware


class ContextMiddleware(BaseMiddleware):
    """Прокидывает similarity_client в хендлеры."""

    def __init__(self, similarity_client):
        super().__init__()
        self.similarity_client = similarity_client

    async def __call__(self, handler, event, data):
        data["similarity_client"] = self.similarity_client
        return await handler(event, data)
