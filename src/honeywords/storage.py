from src.auth.database import get_connection
from src.auth.password_security import hash_password


def initialize_honeyword_tables():
    """Create separate tables for honeyword accounts and candidates."""

    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS honeyword_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS honeyword_candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                candidate_index INTEGER NOT NULL,
                password_hash TEXT NOT NULL,
                UNIQUE(user_id, candidate_index),
                FOREIGN KEY(user_id) REFERENCES honeyword_users(id)
            )
        """)

        connection.commit()

    finally:
        connection.close()


def store_candidate_hashes(user_id: int, candidates: list):
    """Hash and store all password candidates."""

    if len(candidates) < 2:
        raise ValueError("At least two candidates are required.")

    if len(set(candidates)) != len(candidates):
        raise ValueError("Candidates must be unique.")

    # Hash every candidate separately using Argon2id.
    hashed_candidates = [
        (user_id, index, hash_password(candidate))
        for index, candidate in enumerate(candidates)
    ]

    connection = get_connection()

    try:
        connection.executemany("""
            INSERT INTO honeyword_candidates
            (user_id, candidate_index, password_hash)
            VALUES (?, ?, ?)
        """, hashed_candidates)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_candidate_hashes(user_id: int):
    """Retrieve stored candidate hashes for a user."""

    connection = get_connection()

    try:
        rows = connection.execute("""
            SELECT candidate_index, password_hash
            FROM honeyword_candidates
            WHERE user_id = ?
            ORDER BY candidate_index
        """, (user_id,)).fetchall()

        return rows

    finally:
        connection.close()
