
import sqlite3

from src.auth.database import get_connection, initialize_database
from src.honeychecker.database import initialize_honeychecker_database
import sqlite3

from src.auth.database import get_connection
from src.auth.password_security import verify_password
from src.honeywords.generator import generate_decoys
from src.honeywords.storage import (
    initialize_honeyword_tables,
    store_candidate_hashes,
    get_candidate_hashes
)
from src.honeychecker.client import (
    register_index_remotely,
    check_index_remotely
)


def initialize_system():
    """Initialize all databases and authentication tables."""
    initialize_database()
    initialize_honeychecker_database()
    initialize_honeyword_tables()

def initialize_system():
    """Initialize the authentication-side database tables."""
    initialize_honeyword_tables()


def register_honeyword_user(
    username: str,
    password: str,
    candidate_count: int = 5
) -> bool:
    """Register a user and store their genuine index remotely."""

    if not username or not password:
        return False

    candidates, genuine_index = generate_decoys(
    password,
    count=candidate_count
)

    connection = get_connection()

    try:
        cursor = connection.execute(
            "INSERT INTO honeyword_users (username) VALUES (?)",
            (username,)
        )
        user_id = cursor.lastrowid
        connection.commit()

    except sqlite3.IntegrityError:
        connection.rollback()
        return False

    finally:
        connection.close()

    try:
        store_candidate_hashes(user_id, candidates)

        result = register_index_remotely(
            user_id,
            genuine_index
        )

        if result != "REGISTERED":
            raise RuntimeError("Honeychecker registration failed.")

        return True

    except Exception:
        # Remove incomplete authentication-side registration.
        connection = get_connection()

        try:
            connection.execute(
                "DELETE FROM honeyword_candidates WHERE user_id = ?",
                (user_id,)
            )
            connection.execute(
                "DELETE FROM honeyword_users WHERE id = ?",
                (user_id,)
            )
            connection.commit()

        finally:
            connection.close()

        raise


def login_honeyword_user(username: str, password: str) -> str:
    """Authenticate a user through the remote Honeychecker service."""

    connection = get_connection()

    try:
        user = connection.execute(
            "SELECT id FROM honeyword_users WHERE username = ?",
            (username,)
        ).fetchone()

    finally:
        connection.close()

    if user is None:
        return "INVALID_CREDENTIALS"

    user_id = user["id"]
    candidates = get_candidate_hashes(user_id)

    matched_index = None

    for candidate in candidates:
        if verify_password(password, candidate["password_hash"]):
            matched_index = candidate["candidate_index"]
            break

    if matched_index is None:
        return "INVALID_CREDENTIALS"

    try:
        result = check_index_remotely(
            user_id,
            matched_index
        )

    except RuntimeError:
        return "HONEY_CHECKER_UNAVAILABLE"

    if result == "GENUINE":
        return "AUTHENTICATED"

    if result == "HONEYWORD":
        return "HONEYWORD_DETECTED"

    return "SYSTEM_ERROR"
