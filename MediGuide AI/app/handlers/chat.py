from __future__ import annotations

import logging

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from app.db.repository import ChatRepository
from app.i18n import CALLBACKS, build_action_keyboard, build_main_keyboard, button, detect_default_language, t
from app.services.gemini import GeminiService
from app.services.safety import analyze_urgent_risk, with_disclaimer
from app.utils.text import split_text

router = Router(name=__name__)
logger = logging.getLogger(__name__)


async def resolve_user_language(message: Message, repository: ChatRepository) -> str:
    user = message.from_user
    if user is None:
        return "ru"

    language = await repository.get_user_language(user.id)
    if language:
        return language
    return detect_default_language(user.language_code)


@router.message(Command("clear"))
@router.message(F.text.in_({button("ru", "clear"), button("uz", "clear")}))
async def clear_handler(message: Message, repository: ChatRepository) -> None:
    user = message.from_user
    language = await resolve_user_language(message, repository)
    if user is None:
        await message.answer(t(language, "user_unknown"), reply_markup=build_main_keyboard(language))
        return

    await repository.clear_history(user.id)
    await message.answer(t(language, "history_cleared"), reply_markup=build_main_keyboard(language))


@router.message(~F.text)
async def unsupported_content_handler(message: Message, repository: ChatRepository) -> None:
    language = await resolve_user_language(message, repository)
    await message.answer(t(language, "unsupported_content"), reply_markup=build_main_keyboard(language))


@router.message(F.text)
async def chat_handler(
    message: Message,
    repository: ChatRepository,
    gemini_service: GeminiService,
    history_limit: int,
) -> None:
    assert message.text is not None
    user = message.from_user
    language = await resolve_user_language(message, repository)
    if user is None:
        await message.answer(t(language, "user_unknown"), reply_markup=build_main_keyboard(language))
        return

    user_text = message.text.strip()
    if not user_text:
        await message.answer(t(language, "empty_text"), reply_markup=build_main_keyboard(language))
        return

    try:
        await repository.upsert_user(
            telegram_user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            language=language,
        )
        risk = analyze_urgent_risk(user_text, language=language)
        history = await repository.get_recent_messages(user.id, limit=history_limit)
        await repository.add_message(user.id, "user", user_text)
        reply = await gemini_service.generate_reply(
            user_message=user_text,
            history=history,
            language=language,
            urgent_notice=risk.notice,
        )

        if risk.notice:
            reply = f"🚑 {risk.notice}\n\n{reply}"

        final_text = with_disclaimer(reply, language=language)
        await repository.add_message(user.id, "assistant", final_text)

        for chunk in split_text(final_text):
            await message.answer(chunk, reply_markup=build_main_keyboard(language))
        await message.answer(
            t(language, "after_answer"),
            reply_markup=build_action_keyboard(language),
        )
    except Exception:
        logger.exception("Failed to process message from user_id=%s", user.id)
        fallback_text = with_disclaimer(t(language, "fallback"), language=language)
        for chunk in split_text(fallback_text):
            await message.answer(chunk, reply_markup=build_main_keyboard(language))


@router.callback_query(F.data == CALLBACKS["new_question"])
async def new_question_callback(callback: CallbackQuery, repository: ChatRepository) -> None:
    language = await repository.get_user_language(callback.from_user.id) or detect_default_language(
        callback.from_user.language_code
    )
    await callback.message.answer(
        t(language, "new_question_hint"),
        reply_markup=build_main_keyboard(language),
    )
    await callback.answer()


@router.callback_query(F.data == CALLBACKS["clear_history"])
async def clear_history_callback(callback: CallbackQuery, repository: ChatRepository) -> None:
    language = await repository.get_user_language(callback.from_user.id) or detect_default_language(
        callback.from_user.language_code
    )
    await repository.clear_history(callback.from_user.id)
    await callback.message.answer(
        t(language, "history_cleared"),
        reply_markup=build_main_keyboard(language),
    )
    await callback.answer()
