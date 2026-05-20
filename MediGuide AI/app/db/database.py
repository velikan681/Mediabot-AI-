from __future__ import annotations

from pathlib import Path

import aiosqlite


class Database:
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path

    async def initialize(self) -> None:
        self._db_path.parent.mkdir(parents=True, exist_ok=True)

        async with aiosqlite.connect(self._db_path) as connection:
            await connection.execute("PRAGMA journal_mode=WAL;")
            await connection.execute("PRAGMA foreign_keys=ON;")
            await connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    telegram_user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    language TEXT DEFAULT 'ru',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            await self._ensure_language_column(connection)
            await connection.execute(
                """
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_user_id INTEGER NOT NULL,
                    role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
                    content TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (telegram_user_id) REFERENCES users(telegram_user_id)
                        ON DELETE CASCADE
                )
                """
            )
            await connection.commit()

    async def _ensure_language_column(self, connection: aiosqlite.Connection) -> None:
        cursor = await connection.execute("PRAGMA table_info(users)")
        columns = await cursor.fetchall()
        column_names = {column[1] for column in columns}

        if "language" not in column_names:
            await connection.execute("ALTER TABLE users ADD COLUMN language TEXT DEFAULT 'ru'")

        await connection.execute("UPDATE users SET language = 'ru' WHERE language IS NULL")
