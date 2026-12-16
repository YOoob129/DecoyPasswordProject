import pytest

from src.auth.authentication import register_user, login_user
from src.auth.database import get_connection, initialize_database


@pytest.fixture(autouse=True)
def clean_database():
    initialize_database()

    connection = get_connection()
    connection.execute("DELETE FROM users")
    connection.commit()
    connection.close()

    yield


def test_user_registration():
    assert register_user("eyob", "SecurePass123!") is True


def test_successful_login():
    register_user("eyob", "SecurePass123!")
    assert login_user("eyob", "SecurePass123!") is True


def test_incorrect_password():
    register_user("eyob", "SecurePass123!")
    assert login_user("eyob", "WrongPassword123!") is False


def test_nonexistent_user():
    assert login_user("unknown", "SomePassword123!") is False


def test_duplicate_username():
    register_user("eyob", "SecurePass123!")
    assert register_user("eyob", "AnotherPassword123!") is False
