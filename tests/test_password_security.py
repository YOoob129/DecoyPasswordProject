
from src.auth.password_security import (
    hash_password,
    verify_password
)


def test_password_hashing():

    password = "Eyob_Secure123!"

    hashed = hash_password(password)

    # Hash should not equal the original password
    assert hashed != password

    # Correct password should verify
    assert verify_password(password, hashed) is True

    # Incorrect password should fail
    assert verify_password("WrongPassword", hashed) is False


def test_same_password_produces_different_hashes():

    password = "Eyob_Secure123!"

    hash1 = hash_password(password)
    hash2 = hash_password(password)

    # Random salts should produce different hashes
    assert hash1 != hash2

    # Both hashes should verify the original password
    assert verify_password(password, hash1) is True
    assert verify_password(password, hash2) is True
