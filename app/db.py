from __future__ import annotations

import sqlite3
from pathlib import Path


def connect(db_path: str | Path = ":memory:") -> sqlite3.Connection:
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            email TEXT NOT NULL,
            display_name TEXT NOT NULL,
            api_token TEXT NOT NULL
        )
        """
    )
    connection.execute(
        """
        INSERT OR IGNORE INTO users (id, email, display_name, api_token)
        VALUES (1, 'swarna@example.com', 'Swarna', 'secret-token-123')
        """
    )
    connection.commit()
