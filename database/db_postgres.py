
import os
import psycopg
from dotenv import load_dotenv

#Load database connection settings from .env file
load_dotenv()


def get_connection():
    #Establish a connection to the PostgreSQL database using the DATABASE_URL environment variable.
    
    #Retrieve the database URL from environment variables
    database_url = os.getenv("DATABASE_URL")

    #Check if the database URL is set, raise an error if not.
    if not database_url:
        raise RuntimeError("DATABASE_URL environment variable not set.")
    
    #Connect to the PostgreSQL database using psycopg and return the connection object.
    return psycopg.connect(database_url)


def initialize_database():
    #Create the necessary tables in the database if they do not already exist.
    with get_connection() as connection:
        #Create the user_preferences table to store user language preferences.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS user_preferences (
                discord_user_id TEXT PRIMARY KEY,
                preferred_language TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        #Create the translation_requests table to log translation requests made by users.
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
    #Save or update the preferred language for a user in the user_preferences table.
    with get_connection() as connection:
        #Insert or update the user's preferred language in the user_preferences table.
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
    #Retrieve the preferred language for a user from the user_preferences table.
    with get_connection() as connection:
        #Find the user's preferred language in the user_preferences table.
        result = connection.execute("""
            SELECT preferred_language
            FROM user_preferences
            WHERE discord_user_id = %s
        """, (str(discord_user_id),)).fetchone()
    #Return the preferred language if found, otherwise return None.
    return result[0] if result else None


def log_translation_request(
    discord_user_id,
    source_language,
    target_language,
    status="completed"
):
    #Record a translation request in the translation_requests table with the provided details.
    with get_connection() as connection:
        #Insert a new translation request record into the translation_requests table.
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
