from __future__ import annotations

from pathlib import Path
from typing import Any

import aiosqlite


class ChatRepository:
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path

    async def upsert_user(
        self,
        telegram_user_id: int,
        username: str | None,
        first_name: str | None,
        language: str,
    ) -> None:
        async with aiosqlite.connect(self._db_path) as connection:
            await connection.execute("PRAGMA foreign_keys=ON;")
            await connection.execute(
                """
                INSERT INTO users (telegram_user_id, username, first_name, language)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(telegram_user_id) DO UPDATE SET
                    username = excluded.username,
                    first_name = excluded.first_name,
                    updated_at = CURRENT_TIMESTAMP
                """,
                (telegram_user_id, username, first_name, language),
            )
            await connection.commit()

    async def get_user_language(self, telegram_user_id: int) -> str | None:
        async with aiosqlite.connect(self._db_path) as connection:
            cursor = await connection.execute(
                "SELECT language FROM users WHERE telegram_user_id = ?",
                (telegram_user_id,),
            )
            row = await cursor.fetchone()
            if row is None:
                return None
            return row[0]

    async def set_user_language(self, telegram_user_id: int, language: str) -> None:
        async with aiosqlite.connect(self._db_path) as connection:
            await connection.execute(
                """
                UPDATE users
                SET language = ?, updated_at = CURRENT_TIMESTAMP
                WHERE telegram_user_id = ?
                """,
                (language, telegram_user_id),
            )
            await connection.commit()

    async def add_message(self, telegram_user_id: int, role: str, content: str) -> None:
        async with aiosqlite.connect(self._db_path) as connection:
            await connection.execute("PRAGMA foreign_keys=ON;")
            await connection.execute(
                """
                INSERT INTO messages (telegram_user_id, role, content)
                VALUES (?, ?, ?)
                """,
                (telegram_user_id, role, content),
            )
            await connection.commit()

    async def get_recent_messages(
        self,
        telegram_user_id: int,
        limit: int = 12,
    ) -> list[dict[str, Any]]:
        async with aiosqlite.connect(self._db_path) as connection:
            connection.row_factory = aiosqlite.Row
            cursor = await connection.execute(
                """
                SELECT role, content, created_at
                FROM messages
                WHERE telegram_user_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (telegram_user_id, limit),
            )
            rows = await cursor.fetchall()

        messages = [dict(row) for row in rows]
        messages.reverse()
        return messages

    async def clear_history(self, telegram_user_id: int) -> None:
        async with aiosqlite.connect(self._db_path) as connection:
            await connection.execute(
                "DELETE FROM messages WHERE telegram_user_id = ?",
                (telegram_user_id,),
            )
            await connection.commit()
