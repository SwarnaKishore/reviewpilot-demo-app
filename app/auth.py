from __future__ import annotations


class AuthorizationError(Exception):
    pass


def require_same_user(authenticated_user_id: int, requested_user_id: int) -> None:
    if authenticated_user_id != requested_user_id:
        raise AuthorizationError("user cannot access another user's profile")
