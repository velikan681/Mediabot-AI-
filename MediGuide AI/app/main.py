from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.filters.command import BotCommand
from aiogram.types import BotCommandScopeDefault
from aiogram.enums import ParseMode
from aiogram.types import ErrorEvent

from app.config import Settings, load_settings
from app.db.database import Database
from app.db.repository import ChatRepository
from app.handlers.chat import router as chat_router
from app.handlers.common import router as common_router
from app.services.gemini import GeminiService
from app.utils.logging import setup_logging


logger = logging.getLogger(__name__)


async def setup_bot_commands(bot: Bot) -> None:
    await bot.set_my_commands(
        commands=[
            BotCommand(command="start", description="Начать"),
            BotCommand(command="help", description="Помощь"),
            BotCommand(command="privacy", description="Приватность"),
            BotCommand(command="language", description="Сменить язык"),
            BotCommand(command="clear", description="Очистить историю"),
        ],
        scope=BotCommandScopeDefault(),
        language_code="ru",
    )
    await bot.set_my_commands(
        commands=[
            BotCommand(command="start", description="Boshlash"),
            BotCommand(command="help", description="Yordam"),
            BotCommand(command="privacy", description="Maxfiylik"),
            BotCommand(command="language", description="Tilni almashtirish"),
            BotCommand(command="clear", description="Tarixni tozalash"),
        ],
        scope=BotCommandScopeDefault(),
        language_code="uz",
    )


def build_dispatcher(settings: Settings) -> Dispatcher:
    dispatcher = Dispatcher()
    repository = ChatRepository(settings.database_path)
    gemini_service = GeminiService(
        api_key=settings.gemini_api_key,
        model=settings.gemini_model,
    )

    dispatcher["repository"] = repository
    dispatcher["gemini_service"] = gemini_service
    dispatcher["history_limit"] = settings.history_limit

    dispatcher.include_router(common_router)
    dispatcher.include_router(chat_router)

    @dispatcher.errors()
    async def on_error(event: ErrorEvent) -> bool:
        logger.exception("Unhandled Telegram update error", exc_info=event.exception)
        return True

    return dispatcher


async def run_bot() -> None:
    settings = load_settings()
    setup_logging(settings.log_level)

    database = Database(settings.database_path)
    await database.initialize()

    bot = Bot(
        token=settings.telegram_bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    await setup_bot_commands(bot)
    dispatcher = build_dispatcher(settings)

    logger.info("Starting bot with model=%s", settings.gemini_model)
    await dispatcher.start_polling(bot)


def main() -> None:
    asyncio.run(run_bot())
