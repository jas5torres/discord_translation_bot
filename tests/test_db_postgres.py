import unittest
import uuid
from database import db_postgres as db


class TestPostgresDatabase(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        db.initialize_database()

    def setUp(self):
        self.discord_user_id = uuid.uuid4().hex

    def tearDown(self):
        with db.get_connection() as connection:
            connection.execute("""
                DELETE FROM translation_requests
                WHERE discord_user_id = %s
            """, (self.discord_user_id,))

            connection.execute("""
                DELETE FROM user_preferences
                WHERE discord_user_id = %s
            """, (self.discord_user_id,))

    def test_set_preferred_language(self):
        db.set_preferred_language(self.discord_user_id, "es")

        result = db.get_preferred_language(self.discord_user_id)

        self.assertEqual(result, "es")

    def test_missing_preferred_language(self):
        result = db.get_preferred_language(self.discord_user_id)

        self.assertIsNone(result)

    def test_update_preferred_language(self):
        db.set_preferred_language(self.discord_user_id, "es")
        db.set_preferred_language(self.discord_user_id, "fr")

        result = db.get_preferred_language(self.discord_user_id)

        self.assertEqual(result, "fr")

    def test_log_successful_translation(self):
        db.log_translation_request(
            self.discord_user_id, "en", "es", "completed"
        )

        with db.get_connection() as connection:
            result = connection.execute("""
                SELECT discord_user_id, source_language,
                       target_language, status
                FROM translation_requests
                WHERE discord_user_id = %s
            """, (self.discord_user_id,)).fetchone()

        self.assertEqual(
            result,
            (self.discord_user_id, "en", "es", "completed")
        )

    def test_log_failed_translation(self):
        db.log_translation_request(
            self.discord_user_id, "en", "es", "failed"
        )

        with db.get_connection() as connection:
            result = connection.execute("""
                SELECT discord_user_id, source_language,
                       target_language, status
                FROM translation_requests
                WHERE discord_user_id = %s
            """, (self.discord_user_id,)).fetchone()

        self.assertEqual(
            result,
            (self.discord_user_id, "en", "es", "failed")
        )


if __name__ == "__main__":
    unittest.main()