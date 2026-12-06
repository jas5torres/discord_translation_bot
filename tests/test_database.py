import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from database import db

class TestDatabase(unittest.TestCase):
    #Create a temporary database for testing and initialize it before each test, and clean up after each test.
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_db_path = Path(self.temp_dir.name) / "test.db"
        #Redirect the database path to the temporary test database using patching.
        self.db_patcher = patch(
            "database.db.database_path",
            self.test_db_path
        )
        self.db_patcher.start()
        #Initialize the database schema in the temporary test database.
        db.initialize_database()
    #Close the temporary database and clean up the temporary directory after each test.
    def tearDown(self):
        self.db_patcher.stop()
        self.temp_dir.cleanup()
    #Test saving a preferred language for a user in the database.
    def test_set_preferred_language(self):
        db.set_preferred_language("12345", "es")
        result = db.get_preferred_language("12345")
        self.assertEqual(result, "es")
    # Test retrieving a language for a user who has no preference
    def test_missing_preferred_language(self):
        result = db.get_preferred_language("99999")

        self.assertIsNone(result)
    # Test updating a user's preferred language
    def test_update_preferred_language(self):
        db.set_preferred_language("12345", "es")
        db.set_preferred_language("12345", "fr")

        result = db.get_preferred_language("12345")

        self.assertEqual(result, "fr")
    # Test logging a successful translation request
    def test_log_successful_translation(self):
        db.log_translation_request(
            "12345",
            "en",
            "es",
            "completed"
        )

        connection = db.get_connection()

        result = connection.execute("""
            SELECT discord_user_id, source_language,
                   target_language, status
            FROM translation_requests
        """).fetchone()

        connection.close()

        self.assertEqual(result, ("12345", "en", "es", "completed"))
    # Test logging a failed translation request
    def test_log_failed_translation(self):
        db.log_translation_request(
            "12345",
            "en",
            "es",
            "failed"
        )
        #Retrieve the logged translation request from the database and verify its contents.
        connection = db.get_connection()

        result = connection.execute("""
            SELECT discord_user_id, source_language,
                   target_language, status
            FROM translation_requests
        """).fetchone()

        connection.close()

        self.assertEqual(result, ("12345", "en", "es", "failed"))