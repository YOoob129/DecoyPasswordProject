import sqlite3
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

SOURCE_DB = BASE_DIR / "data" / "users.db"
STOLEN_DB = BASE_DIR / "results" / "stolen_users.db"


def simulate_database_theft():
    """Simulate an attacker stealing only the credential database."""

    if not SOURCE_DB.exists():
        raise FileNotFoundError("Credential database not found.")

    STOLEN_DB.parent.mkdir(parents=True, exist_ok=True)

    shutil.copy2(SOURCE_DB, STOLEN_DB)

    connection = sqlite3.connect(STOLEN_DB)

    try:
        users = connection.execute("""
            SELECT id, username
            FROM honeyword_users
        """).fetchall()

        candidates = connection.execute("""
            SELECT user_id, candidate_index, password_hash
            FROM honeyword_candidates
        """).fetchall()

    finally:
        connection.close()

    print("DATABASE THEFT SIMULATION")
    print("-------------------------")
    print("Stolen users:", len(users))
    print("Stolen candidate hashes:", len(candidates))

    print("\nCandidate hash information:")

    for user_id, index, password_hash in candidates:
        print(
            f"User ID: {user_id}, "
            f"Index: {index}, "
            f"Hash: {password_hash[:25]}..."
        )

    print("\nHoneychecker database copied:", False)


if __name__ == "__main__":
    simulate_database_theft()
