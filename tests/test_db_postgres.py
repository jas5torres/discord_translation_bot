import unittest
import uuid
from database import db_postgres as db


class TestPostgresDatabase(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        #Initialize the database schema before running any tests.
        db.initialize_database()

    def setUp(self):
        #Generate a unique Discord user ID for each test to avoid conflicts in the database.
        self.discord_user_id = uuid.uuid4().hex

    def tearDown(self):
        #Clean up the database after each test by deleting any entries related to the test Discord user ID.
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
        #Save a preferred language for a user in the database and verify that it was saved correctly.
        db.set_preferred_language(self.discord_user_id, "es")

        result = db.get_preferred_language(self.discord_user_id)

        self.assertEqual(result, "es")

    def test_missing_preferred_language(self):
        #Test retrieving a language for a user who has no preference set in the database.
        result = db.get_preferred_language(self.discord_user_id)

        self.assertIsNone(result)

    def test_update_preferred_language(self):
        #Test updating a user's preferred language in the database and verify that the update was successful.
        db.set_preferred_language(self.discord_user_id, "es")
        db.set_preferred_language(self.discord_user_id, "fr")

        result = db.get_preferred_language(self.discord_user_id)

        self.assertEqual(result, "fr")

    def test_log_successful_translation(self):
        #Log a successful translation request in the database and verify that it was logged correctly.
        db.log_translation_request(
            self.discord_user_id, "en", "es", "completed"
        )

        with db.get_connection() as connection:
            #Retrieve the logged translation request from the database and verify its contents.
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
        #Log a failed translation request in the database and verify that it was logged correctly.
        db.log_translation_request(
            self.discord_user_id, "en", "es", "failed"
        )

        with db.get_connection() as connection:
            #Retrieve the logged translation request from the database and verify its contents.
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