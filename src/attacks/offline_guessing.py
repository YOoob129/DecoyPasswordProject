
import sqlite3
from pathlib import Path

from src.auth.password_security import verify_password

BASE_DIR = Path(__file__).resolve().parents[2]
STOLEN_DB = BASE_DIR / "results" / "stolen_users.db"

# Small, controlled dictionary for our demonstration.
WORDLIST = [
    "RealPass123!",
    "DecoyPass123!",
    "Welcome123!",
    "Password123!"
]

TARGET_USERNAME = "eyob_decoy_test"


def simulate_offline_guessing():
    if not STOLEN_DB.exists():
        raise FileNotFoundError("Stolen database not found.")

    connection = sqlite3.connect(STOLEN_DB)

    try:
        user = connection.execute(
            """
            SELECT id
            FROM honeyword_users
            WHERE username = ?
            """,
            (TARGET_USERNAME,)
        ).fetchone()

        if user is None:
            print("Target account not found.")
            print("Refresh the stolen database first.")
            return

        user_id = user[0]

        candidates = connection.execute(
            """
            SELECT candidate_index, password_hash
            FROM honeyword_candidates
            WHERE user_id = ?
            ORDER BY candidate_index
            """,
            (user_id,)
        ).fetchall()

    finally:
        connection.close()

    recovered_indexes = []

    for candidate_index, stored_hash in candidates:
        for guess in WORDLIST:
            if verify_password(guess, stored_hash):
                recovered_indexes.append(candidate_index)
                break

    print("\nOFFLINE PASSWORD-GUESSING SIMULATION")
    print("-----------------------------------")
    print("Target account:", TARGET_USERNAME)
    print("Candidate hashes:", len(candidates))
    print("Dictionary guesses:", len(WORDLIST))
    print("Recovered candidate indexes:", recovered_indexes)
    print(
        "Recovered candidates:",
        f"{len(recovered_indexes)} of {len(candidates)}"
    )
    print("Honeychecker database available to attacker: No")


if __name__ == "__main__":
    simulate_offline_guessing()
