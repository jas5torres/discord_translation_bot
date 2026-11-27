
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL environment variable not set.")

    return psycopg.connect(database_url)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS user_preferences (
                discord_user_id TEXT PRIMARY KEY,
                preferred_language TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS translation_requests (
                id SERIAL PRIMARY KEY,
                discord_user_id TEXT NOT NULL,
                source_language TEXT,
                target_language TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'completed'
            )
        """)


def set_preferred_language(discord_user_id, language):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO user_preferences (
                discord_user_id,
                preferred_language
            )
            VALUES (%s, %s)
            ON CONFLICT (discord_user_id)
            DO UPDATE SET
                preferred_language = EXCLUDED.preferred_language,
                updated_at = CURRENT_TIMESTAMP
        """, (str(discord_user_id), language))


def get_preferred_language(discord_user_id):
    with get_connection() as connection:
        result = connection.execute("""
            SELECT preferred_language
            FROM user_preferences
            WHERE discord_user_id = %s
        """, (str(discord_user_id),)).fetchone()

    return result[0] if result else None


def log_translation_request(
    discord_user_id,
    source_language,
    target_language,
    status="completed"
):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO translation_requests (
                discord_user_id,
                source_language,
                target_language,
                status
            )
            VALUES (%s, %s, %s, %s)
        """, (
            str(discord_user_id),
            source_language,
            target_language,
            status
        ))
