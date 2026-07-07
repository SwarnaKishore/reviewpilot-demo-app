from __future__ import annotations

import sqlite3

from app.auth import require_same_user


def get_profile(connection: sqlite3.Connection, authenticated_user_id: int, requested_user_id: int) -> dict:
    require_same_user(authenticated_user_id, requested_user_id)
    row = connection.execute(
        "SELECT id, email, display_name FROM users WHERE id = ?",
        (requested_user_id,),
    ).fetchone()
    if row is None:
        raise LookupError("profile not found")
    return {
        "id": row["id"],
        "email": row["email"],
        "display_name": row["display_name"],
    }
