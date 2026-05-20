from __future__ import annotations

from app.i18n import BUTTONS


def resolve_language_choice(text: str | None) -> str | None:
    if not text:
        return None

    normalized = text.strip()
    if normalized == BUTTONS["ru"]["lang_ru"]:
        return "ru"
    if normalized == BUTTONS["uz"]["lang_uz"]:
        return "uz"
    return None
