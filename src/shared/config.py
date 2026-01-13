"""Конфигурация приложения."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseConfig(BaseSettings):
    """Base config class"""

    model_config = SettingsConfigDict(extra="ignore", frozen=True)


class UserSettings(BaseConfig):
    """Класс конфигурации пользователя."""

    api_id: int
    api_hash: str
    forward_bot_name: str
    id: int


class BotSettings(BaseConfig):
    """Класс конфигурации бота."""

    token: str
    forward_channel_id: str
    admin_id: int


class Config(BaseConfig):
    """Класс конфигурации приложения."""

    tg_user: UserSettings
    bot: BotSettings

    model_config = SettingsConfigDict(
        env_nested_delimiter="__",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )


conf = Config()
