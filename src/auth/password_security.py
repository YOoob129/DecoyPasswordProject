
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError

# Configure Argon2id password hashing
password_hasher = PasswordHasher(
    time_cost=3,
    memory_cost=65536,
    parallelism=4,
    hash_len=32,
    salt_len=16
)


def hash_password(password: str) -> str:
    """Generate a secure Argon2id password hash."""

    return password_hasher.hash(password)


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a password against its stored hash."""

    try:
        return password_hasher.verify(stored_hash, password)

    except (VerifyMismatchError, VerificationError):
        return False
