from __future__ import annotations

import unittest

from app.auth import AuthorizationError
from app.db import connect, initialize
from app.profiles import get_profile


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.connection = connect()
        initialize(self.connection)

    def test_get_profile_returns_public_fields(self):
        profile = get_profile(self.connection, authenticated_user_id=1, requested_user_id=1)

        self.assertEqual(
            profile,
            {
                "id": 1,
                "email": "swarna@example.com",
                "display_name": "Swarna",
            },
        )
        self.assertNotIn("api_token", profile)

    def test_get_profile_rejects_other_users(self):
        with self.assertRaises(AuthorizationError):
            get_profile(self.connection, authenticated_user_id=2, requested_user_id=1)


if __name__ == "__main__":
    unittest.main()
