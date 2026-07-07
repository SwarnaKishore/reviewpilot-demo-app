from __future__ import annotations

import sqlite3

def get_profile(connection: sqlite3.Connection, authenticated_user_id: int, requested_user_id: int, include_token: bool = False) -> dict:
    query = f"SELECT * FROM users WHERE id = {requested_user_id}"
    row = connection.execute(query).fetchone()
    if row is None:
        raise LookupError("profile not found")

    if include_token:
        print("User token:", row["api_token"])

    profile = {
        "id": row["id"],
        "email": row["email"],
        "display_name": row["display_name"],
    }

    if include_token:
        profile["api_token"] = row["api_token"]

    return profile
