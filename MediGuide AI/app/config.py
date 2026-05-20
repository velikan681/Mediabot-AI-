from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


SOURCE_BASE_DIR = Path(__file__).resolve().parent.parent
RUNTIME_BASE_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else SOURCE_BASE_DIR
DEFAULT_DB_PATH = RUNTIME_BASE_DIR / "data" / "mediguide.db"


@dataclass(slots=True)
class Settings:
    telegram_bot_token: str
    gemini_api_key: str
    gemini_model: str
    database_path: Path
    log_level: str
    history_limit: int = 12


def load_settings() -> Settings:
    env_candidates = [
        RUNTIME_BASE_DIR / ".env",
        RUNTIME_BASE_DIR / "data" / ".env",
    ]
    for env_path in env_candidates:
        if env_path.exists():
            load_dotenv(env_path)
            break

    telegram_bot_token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    gemini_api_key = os.getenv("GEMINI_API_KEY", "").strip()
    gemini_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite").strip()
    database_raw = os.getenv("DATABASE_PATH", str(DEFAULT_DB_PATH)).strip()
    log_level = os.getenv("LOG_LEVEL", "INFO").strip().upper()

    if not telegram_bot_token:
        raise ValueError("TELEGRAM_BOT_TOKEN is missing in .env")
    if not gemini_api_key:
        raise ValueError("GEMINI_API_KEY is missing in .env")

    database_path = Path(database_raw)
    if not database_path.is_absolute():
        database_path = RUNTIME_BASE_DIR / database_path

    return Settings(
        telegram_bot_token=telegram_bot_token,
        gemini_api_key=gemini_api_key,
        gemini_model=gemini_model,
        database_path=database_path,
        log_level=log_level,
    )
