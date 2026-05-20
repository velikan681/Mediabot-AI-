from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from app.db.repository import ChatRepository
from app.i18n import (
    CALLBACKS,
    build_inline_language_keyboard,
    build_language_keyboard,
    build_main_keyboard,
    button,
    detect_default_language,
    t,
)
from app.services.language import resolve_language_choice

router = Router(name=__name__)


async def current_language(message: Message, repository: ChatRepository) -> str:
    user = message.from_user
    if user is None:
        return "ru"

    language = await repository.get_user_language(user.id)
    if language:
        return language
    return detect_default_language(user.language_code)


@router.message(Command("start"))
async def start_handler(message: Message, repository: ChatRepository) -> None:
    user = message.from_user
    if user is None:
        await message.answer(t("ru", "user_unknown"), reply_markup=build_main_keyboard("ru"))
        return

    language = await repository.get_user_language(user.id)
    if language is None:
        language = detect_default_language(user.language_code)

    await repository.upsert_user(
        telegram_user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        language=language,
    )
    await message.answer(t(language, "start"), reply_markup=build_main_keyboard(language))


@router.message(Command("help"))
@router.message(F.text.in_({button("ru", "help"), button("uz", "help")}))
async def help_handler(message: Message, repository: ChatRepository) -> None:
    language = await current_language(message, repository)
    await message.answer(t(language, "help"), reply_markup=build_main_keyboard(language))


@router.message(Command("privacy"))
@router.message(F.text.in_({button("ru", "privacy"), button("uz", "privacy")}))
async def privacy_handler(message: Message, repository: ChatRepository) -> None:
    language = await current_language(message, repository)
    await message.answer(t(language, "privacy"), reply_markup=build_main_keyboard(language))


@router.message(Command("language"))
@router.message(F.text.in_({button("ru", "language"), button("uz", "language")}))
async def language_handler(message: Message, repository: ChatRepository) -> None:
    language = await current_language(message, repository)
    await message.answer(
        t(language, "language_prompt"),
        reply_markup=build_inline_language_keyboard(),
    )


@router.message(F.text.in_({button("ru", "symptoms"), button("uz", "symptoms")}))
async def symptoms_hint_handler(message: Message, repository: ChatRepository) -> None:
    language = await current_language(message, repository)
    await message.answer(t(language, "symptoms_hint"), reply_markup=build_main_keyboard(language))


@router.message(F.text.in_({button("ru", "lang_ru"), button("uz", "lang_uz")}))
async def set_language_handler(message: Message, repository: ChatRepository) -> None:
    user = message.from_user
    if user is None:
        await message.answer(t("ru", "user_unknown"), reply_markup=build_main_keyboard("ru"))
        return

    new_language = resolve_language_choice(message.text)
    if new_language is None:
        language = await current_language(message, repository)
        await message.answer(t(language, "language_prompt"), reply_markup=build_language_keyboard(language))
        return

    old_language = await repository.get_user_language(user.id)
    if old_language is None:
        await repository.upsert_user(
            telegram_user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            language=detect_default_language(user.language_code),
        )

    await repository.set_user_language(user.id, new_language)
    text_key = "language_changed_ru" if new_language == "ru" else "language_changed_uz"
    await message.answer(t(new_language, text_key), reply_markup=build_main_keyboard(new_language))


@router.callback_query(F.data == CALLBACKS["open_language"])
async def open_language_callback(
    callback: CallbackQuery,
    repository: ChatRepository,
) -> None:
    user = callback.from_user
    language = await repository.get_user_language(user.id) or detect_default_language(user.language_code)
    if callback.message is None:
        await callback.answer()
        return
    await callback.message.answer(
        t(language, "language_prompt"),
        reply_markup=build_inline_language_keyboard(),
    )
    await callback.answer()


@router.callback_query(F.data.in_({CALLBACKS["lang_ru"], CALLBACKS["lang_uz"]}))
async def set_language_callback(
    callback: CallbackQuery,
    repository: ChatRepository,
) -> None:
    user = callback.from_user
    new_language = "ru" if callback.data == CALLBACKS["lang_ru"] else "uz"
    if callback.message is None:
        await callback.answer()
        return

    old_language = await repository.get_user_language(user.id)
    if old_language is None:
        await repository.upsert_user(
            telegram_user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            language=detect_default_language(user.language_code),
        )

    await repository.set_user_language(user.id, new_language)
    text_key = "language_changed_ru" if new_language == "ru" else "language_changed_uz"
    await callback.message.answer(
        t(new_language, text_key),
        reply_markup=build_main_keyboard(new_language),
    )
    await callback.answer()
