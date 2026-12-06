import sqlite3
from pathlib import Path

database_path = Path(__file__).resolve().parent/"bot.db"

def get_connection():
    connection = sqlite3.connect(database_path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection
def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Create table for Discord user's preferred language
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_preferences(
        discord_user_id TEXT PRIMARY KEY, 
        preferred_language TEXT NOT NULL,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
    """)

    #Create another table to store information about the translation requests
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS translation_requests(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        discord_user_id TEXT NOT NULL,
        source_language TEXT,
        target_language TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        status TEXT DEFAULT 'completed'
    )""")
    connection.commit()
    connection.close()
#Save or update the preferred language for a user in the database.
def set_preferred_language(discord_user_id, language):
    connection = get_connection()
    connection.execute("""
        INSERT INTO user_preferences(discord_user_id, preferred_language)
        VALUES (?, ?)
        ON CONFLICT(discord_user_id)
        DO UPDATE SET
            preferred_language = excluded.preferred_language,
            updated_at = CURRENT_TIMESTAMP
    """, (str(discord_user_id), language))
    connection.commit()
    connection.close()
#Retrieve the preferred language for a user from the database.
def get_preferred_language(discord_user_id):
    connection = get_connection()

    cursor = connection.execute("""
        SELECT preferred_language
        FROM user_preferences
        WHERE discord_user_id=?
        """, (str(discord_user_id),))

    result = cursor.fetchone()
    connection.close()

    return result[0] if result else None
#Record a translation request in the database with the provided details.
def log_translation_request(
        discord_user_id, 
        source_language,
        target_language,
        status="completed"
):
    connection = get_connection()
    connection.execute("""
        INSERT INTO translation_requests (discord_user_id,
        source_language,
        target_language,
        status)

        VALUES (?, ?, ?, ?)
        """, (str(discord_user_id), source_language, target_language, status))
    connection.commit()
    connection.close()
#Allow the DB to be initialized when the script is run directly, ensuring that the necessary tables are created.
if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully.")