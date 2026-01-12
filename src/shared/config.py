"""Конфигурация приложения."""

from pydantic_settings import BaseSettings
from pydantic import BaseModel


class UserSettings(BaseModel):
    """Класс конфигурации пользователя."""

    api_id: int
    api_hash: str
    forward_bot_name: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        env_prefix = "user_"


class BotSettings(BaseModel):
    """Класс конфигурации бота."""

    bot_token: str
    forward_channel_id: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        env_prefix = "bot_"


class Config(BaseSettings):
    """Класс конфигурации приложения."""

    user: UserSettings = UserSettings()  # type: ignore
    bot: BotSettings = BotSettings()  # type: ignore

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


conf = Config()
