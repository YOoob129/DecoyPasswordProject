
from src.auth.database import get_connection, initialize_database
from src.auth.password_security import hash_password, verify_password


def register_user(username: str, password: str) -> bool:
    """Register a new user with a securely hashed password."""

    if not username or not password:
        return False

    password_hash = hash_password(password)

    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO users (username, password_hash)
            VALUES (?, ?)
            """,
            (username, password_hash)
        )

        connection.commit()
        return True

    except Exception:
        return False

    finally:
        connection.close()


def login_user(username: str, password: str) -> bool:
    """Authenticate a user using their password."""

    connection = get_connection()

    try:
        user = connection.execute(
            """
            SELECT password_hash
            FROM users
            WHERE username = ?
            """,
            (username,)
        ).fetchone()

        if user is None:
            return False

        return verify_password(password, user["password_hash"])

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    print("Authentication module ready!")
