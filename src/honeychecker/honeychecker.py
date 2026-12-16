from src.honeychecker.database import get_honeychecker_connection


def store_genuine_index(user_id: int, genuine_index: int):
    """Store the genuine password candidate index."""

    if genuine_index < 0:
        raise ValueError("Genuine index cannot be negative.")

    connection = get_honeychecker_connection()

    try:
        connection.execute("""
            INSERT INTO honeychecker (user_id, genuine_index)
            VALUES (?, ?)
            ON CONFLICT(user_id)
            DO UPDATE SET genuine_index = excluded.genuine_index
        """, (user_id, genuine_index))

        connection.commit()

    finally:
        connection.close()


def check_password_index(user_id: int, submitted_index: int) -> str:
    """Determine whether the submitted candidate is genuine or a decoy."""

    connection = get_honeychecker_connection()

    try:
        record = connection.execute("""
            SELECT genuine_index
            FROM honeychecker
            WHERE user_id = ?
        """, (user_id,)).fetchone()

        if record is None:
            return "UNKNOWN_USER"

        if submitted_index == record["genuine_index"]:
            return "GENUINE"

        return "HONEYWORD"

    finally:
        connection.close()
