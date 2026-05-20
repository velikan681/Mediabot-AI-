from __future__ import annotations

from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)


DEFAULT_LANGUAGE = "ru"
SUPPORTED_LANGUAGES = {"ru", "uz"}

CALLBACKS = {
    "new_question": "new_question",
    "clear_history": "clear_history",
    "open_language": "open_language",
    "lang_ru": "lang_ru",
    "lang_uz": "lang_uz",
}

BUTTONS = {
    "ru": {
        "symptoms": "🩺 Описать симптомы",
        "help": "❓ Помощь",
        "privacy": "🔒 Приватность",
        "clear": "🗑 Очистить историю",
        "language": "🌐 Язык",
        "lang_ru": "🇷🇺 Русский",
        "lang_uz": "🇺🇿 O'zbekcha",
    },
    "uz": {
        "symptoms": "🩺 Alomatlarni yozish",
        "help": "❓ Yordam",
        "privacy": "🔒 Maxfiylik",
        "clear": "🗑 Tarixni tozalash",
        "language": "🌐 Til",
        "lang_ru": "🇷🇺 Русский",
        "lang_uz": "🇺🇿 O'zbekcha",
    },
}

TEXTS = {
    "ru": {
        "start": (
            "👋 Здравствуйте! Я <b>MediGuide AI</b>.\n\n"
            "🩺 Помогаю простым языком разобраться с симптомами и общими вопросами о здоровье.\n"
            "⚠️ Я не ставлю диагноз и не заменяю врача.\n\n"
            "Что можно сделать сейчас:\n"
            "• описать симптомы;\n"
            "• задать вопрос о самочувствии;\n"
            "• открыть помощь, приватность или сменить язык.\n\n"
            "Пример:\n"
            "<i>У меня болит горло, слабость и температура 37.8</i>"
        ),
        "help": (
            "❓ <b>Как пользоваться ботом</b>\n\n"
            "Напишите вопрос о здоровье или опишите симптомы обычным сообщением.\n\n"
            "Примеры:\n"
            "• <i>Второй день болит горло и есть температура</i>\n"
            "• <i>Что делать при легком обезвоживании?</i>\n"
            "• <i>После еды тяжесть в животе, что можно проверить?</i>\n\n"
            "🚑 Если есть сильная боль в груди, выраженная одышка, судороги, потеря сознания "
            "или сильное кровотечение, нужно срочно обратиться за медицинской помощью."
        ),
        "privacy": (
            "🔒 <b>Приватность</b>\n\n"
            "• История сообщений сохраняется, чтобы бот помнил контекст диалога.\n"
            "• Не отправляйте паспортные данные, адрес, ИНН, банковские данные и другую лишнюю личную информацию.\n"
            "• Бот предназначен для общей справочной помощи и не заменяет врача."
        ),
        "symptoms_hint": (
            "🩺 <b>Опишите симптомы в одном сообщении</b>\n\n"
            "Можно написать так:\n"
            "• что беспокоит;\n"
            "• как давно это началось;\n"
            "• есть ли температура, боль, слабость, кашель и другие проявления.\n\n"
            "Чем понятнее описание, тем полезнее будет ответ."
        ),
        "language_prompt": "🌐 <b>Выберите язык интерфейса и ответов бота.</b>",
        "language_changed_ru": "✅ Язык переключен на русский.",
        "language_changed_uz": "✅ Til o'zbekchaga almashtirildi.",
        "history_cleared": "🧹 История диалога очищена.",
        "unsupported_content": "📩 Пока я умею обрабатывать только текстовые сообщения.",
        "user_unknown": "Не удалось определить пользователя. Попробуйте еще раз.",
        "empty_text": "Пожалуйста, отправьте текстовый вопрос или описание симптомов.",
        "fallback": (
            "⚙️ Сейчас не получилось обработать запрос. Попробуйте еще раз чуть позже.\n\n"
            "Если у вас выраженное ухудшение состояния, срочно обратитесь к врачу."
        ),
        "disclaimer": "Это не медицинский диагноз. При ухудшении состояния обратитесь к врачу.",
        "emergency_notice": (
            "Похоже, у вас могут быть опасные симптомы. "
            "Нужно срочно обратиться за медицинской помощью или вызвать скорую помощь."
        ),
        "after_answer": "Что хотите сделать дальше?",
        "new_question_hint": "📝 Напишите новый вопрос или опишите симптомы одним сообщением.",
    },
    "uz": {
        "start": (
            "👋 Salom! Men <b>MediGuide AI</b>.\n\n"
            "🩺 Men alomatlar va sog'liq haqidagi umumiy savollarni sodda tilda tushuntirishga yordam beraman.\n"
            "⚠️ Men tashxis qo'ymayman va shifokor o'rnini bosa olmayman.\n\n"
            "Hozir nima qilishingiz mumkin:\n"
            "• alomatlarni yozish;\n"
            "• o'zingizni qanday his qilayotganingiz haqida savol berish;\n"
            "• yordam, maxfiylik yoki tilni o'zgartirish.\n\n"
            "Namuna:\n"
            "<i>Tomog'im og'riyapti, holsizman va haroratim 37.8</i>"
        ),
        "help": (
            "❓ <b>Botdan qanday foydalanish kerak</b>\n\n"
            "Sog'liq bo'yicha savolingizni yozing yoki alomatlarni oddiy xabar bilan tasvirlab bering.\n\n"
            "Misollar:\n"
            "• <i>Ikki kundan beri tomog'im og'riyapti va haroratim bor</i>\n"
            "• <i>Yengil suvsizlanishda nima qilish kerak?</i>\n"
            "• <i>Ovqatdan keyin qorinimda og'irlik bor, nimani tekshirtirish mumkin?</i>\n\n"
            "🚑 Agar kuchli ko'krak og'rig'i, nafas qisilishi, tirishish, hushdan ketish "
            "yoki kuchli qon ketish bo'lsa, zudlik bilan tibbiy yordamga murojaat qiling."
        ),
        "privacy": (
            "🔒 <b>Maxfiylik</b>\n\n"
            "• Xabarlar tarixi saqlanadi, shunda bot suhbat kontekstini eslab qoladi.\n"
            "• Pasport ma'lumotlari, manzil, JShShIR, bank ma'lumotlari va boshqa ortiqcha shaxsiy ma'lumotlarni yubormang.\n"
            "• Bot umumiy ma'lumot uchun mo'ljallangan va shifokor o'rnini bosa olmaydi."
        ),
        "symptoms_hint": (
            "🩺 <b>Alomatlarni bitta xabarda yozing</b>\n\n"
            "Masalan, shunday yozishingiz mumkin:\n"
            "• nima bezovta qilmoqda;\n"
            "• bu qachondan boshlangan;\n"
            "• harorat, og'riq, holsizlik, yo'tal yoki boshqa belgilar bormi.\n\n"
            "Tavsif qanchalik aniq bo'lsa, javob shunchalik foydali bo'ladi."
        ),
        "language_prompt": "🌐 <b>Bot interfeysi va javoblari uchun tilni tanlang.</b>",
        "language_changed_ru": "✅ Язык переключен на русский.",
        "language_changed_uz": "✅ Til o'zbekchaga almashtirildi.",
        "history_cleared": "🧹 Suhbat tarixi tozalandi.",
        "unsupported_content": "📩 Hozircha men faqat matnli xabarlarni qabul qila olaman.",
        "user_unknown": "Foydalanuvchini aniqlab bo'lmadi. Iltimos, yana urinib ko'ring.",
        "empty_text": "Iltimos, matnli savol yoki alomatlar tavsifini yuboring.",
        "fallback": (
            "⚙️ Hozir so'rovni qayta ishlashning imkoni bo'lmadi. Birozdan keyin yana urinib ko'ring.\n\n"
            "Agar ahvolingiz yomonlashayotgan bo'lsa, darhol shifokorga murojaat qiling."
        ),
        "disclaimer": "Bu tibbiy tashxis emas. Ahvol yomonlashsa, shifokorga murojaat qiling.",
        "emergency_notice": (
            "Sizda xavfli alomatlar bo'lishi mumkin. "
            "Zudlik bilan tibbiy yordamga murojaat qiling yoki tez yordam chaqiring."
        ),
        "after_answer": "Keyin nima qilamiz?",
        "new_question_hint": "📝 Yangi savol yozing yoki alomatlarni bitta xabarda tasvirlab bering.",
    },
}


def normalize_language(language: str | None) -> str:
    if language in SUPPORTED_LANGUAGES:
        return language
    return DEFAULT_LANGUAGE


def detect_default_language(telegram_language_code: str | None) -> str:
    if telegram_language_code and telegram_language_code.lower().startswith("uz"):
        return "uz"
    return DEFAULT_LANGUAGE


def t(language: str, key: str) -> str:
    lang = normalize_language(language)
    return TEXTS[lang][key]


def button(language: str, key: str) -> str:
    lang = normalize_language(language)
    return BUTTONS[lang][key]


def build_main_keyboard(language: str) -> ReplyKeyboardMarkup:
    lang = normalize_language(language)
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=button(lang, "symptoms")),
                KeyboardButton(text=button(lang, "help")),
            ],
            [
                KeyboardButton(text=button(lang, "privacy")),
                KeyboardButton(text=button(lang, "language")),
            ],
            [
                KeyboardButton(text=button(lang, "clear")),
            ],
        ],
        resize_keyboard=True,
        input_field_placeholder=(
            "Savol yozing yoki alomatlarni tasvirlab bering..."
            if lang == "uz"
            else "Напишите вопрос о здоровье или опишите симптомы..."
        ),
    )


def build_language_keyboard(language: str) -> ReplyKeyboardMarkup:
    lang = normalize_language(language)
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=BUTTONS["ru"]["lang_ru"]),
                KeyboardButton(text=BUTTONS["uz"]["lang_uz"]),
            ],
            [
                KeyboardButton(text=button(lang, "help")),
            ],
        ],
        resize_keyboard=True,
    )


def build_action_keyboard(language: str) -> InlineKeyboardMarkup:
    lang = normalize_language(language)
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=button(lang, "symptoms"), callback_data=CALLBACKS["new_question"]),
            ],
            [
                InlineKeyboardButton(text=button(lang, "clear"), callback_data=CALLBACKS["clear_history"]),
                InlineKeyboardButton(text=button(lang, "language"), callback_data=CALLBACKS["open_language"]),
            ],
        ]
    )


def build_inline_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=BUTTONS["ru"]["lang_ru"], callback_data=CALLBACKS["lang_ru"]),
                InlineKeyboardButton(text=BUTTONS["uz"]["lang_uz"], callback_data=CALLBACKS["lang_uz"]),
            ]
        ]
    )
