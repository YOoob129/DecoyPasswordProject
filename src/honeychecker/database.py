import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
HONEY_DB_PATH = BASE_DIR / "data" / "honeychecker.db"


def get_honeychecker_connection():
    connection = sqlite3.connect(HONEY_DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_honeychecker_database():
    connection = get_honeychecker_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS honeychecker (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                genuine_index INTEGER NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_honeychecker_database()
    print("Honeychecker database initialized successfully!")
