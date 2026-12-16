import sqlite3
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = Path(os.getenv("DATA_DIR", str(BASE_DIR / "data")))
DATA_DIR.mkdir(parents=True, exist_ok=True)

HONEY_DB_PATH = DATA_DIR / "honeychecker.db"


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
