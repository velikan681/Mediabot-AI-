from __future__ import annotations

from dataclasses import dataclass

from app.i18n import t


EMERGENCY_PATTERNS = (
    "боль в груди",
    "сильная боль в груди",
    "затрудненное дыхание",
    "трудно дышать",
    "не могу дышать",
    "потеря сознания",
    "судороги",
    "сильное кровотечение",
    "онемение половины тела",
    "перекосило лицо",
    "невнятная речь",
    "внезапная слабость",
    "суицид",
    "хочу умереть",
    "не могу пошевелиться",
    "ko'krak og'rig'i",
    "kokrak ogrigi",
    "nafas qisilishi",
    "nafas ololmayapman",
    "hushdan ketish",
    "talvasa",
    "kuchli qon ketish",
    "o'zimni o'ldirmoqchi",
    "ozimni oldirmoqchi",
    "blue lips",
    "chest pain",
    "shortness of breath",
    "can't breathe",
    "cannot breathe",
    "passed out",
    "seizure",
    "heavy bleeding",
    "stroke symptoms",
    "suicidal",
)


@dataclass(slots=True)
class SafetyResult:
    is_emergency: bool
    notice: str | None = None


def analyze_urgent_risk(text: str, language: str) -> SafetyResult:
    normalized = text.lower()
    if any(pattern in normalized for pattern in EMERGENCY_PATTERNS):
        return SafetyResult(is_emergency=True, notice=t(language, "emergency_notice"))
    return SafetyResult(is_emergency=False)


def with_disclaimer(text: str, language: str) -> str:
    disclaimer = t(language, "disclaimer")
    cleaned = text.strip()
    if disclaimer in cleaned:
        return cleaned
    return f"{cleaned}\n\n{disclaimer}"
