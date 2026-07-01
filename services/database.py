import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any


class Database:
    def __init__(self, path: Path):
        self.path = path

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    def init(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS quiz_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    username TEXT,
                    full_name TEXT,
                    animal_key TEXT NOT NULL,
                    scores TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    username TEXT,
                    animal_key TEXT,
                    rating INTEGER NOT NULL,
                    comment TEXT,
                    created_at TEXT NOT NULL
                )
                """
            )
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS contact_requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    username TEXT,
                    full_name TEXT,
                    animal_key TEXT,
                    contact TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )

    def save_quiz_result(
        self,
        *,
        user_id: int,
        username: str | None,
        full_name: str | None,
        animal_key: str,
        scores: dict[str, Any],
    ) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO quiz_results (user_id, username, full_name, animal_key, scores, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (user_id, username, full_name, animal_key, str(scores), datetime.utcnow().isoformat()),
            )

    def save_feedback(
        self,
        *,
        user_id: int,
        username: str | None,
        animal_key: str | None,
        rating: int,
        comment: str | None,
    ) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO feedback (user_id, username, animal_key, rating, comment, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (user_id, username, animal_key, rating, comment, datetime.utcnow().isoformat()),
            )

    def save_contact_request(
        self,
        *,
        user_id: int,
        username: str | None,
        full_name: str | None,
        animal_key: str | None,
        contact: str,
    ) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO contact_requests (user_id, username, full_name, animal_key, contact, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (user_id, username, full_name, animal_key, contact, datetime.utcnow().isoformat()),
            )
