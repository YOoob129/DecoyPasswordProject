import uuid
import src.auth.honeyword_authentication as auth


def test_genuine_password_login():
    username = "genuine_" + uuid.uuid4().hex

    assert auth.register_honeyword_user(
        username, "RealPass123!"
    ) is True

    result = auth.login_honeyword_user(
        username, "RealPass123!"
    )

    assert result == "AUTHENTICATED"


def test_decoy_password_detection(monkeypatch):
    username = "decoy_" + uuid.uuid4().hex

    def fake_generator(password, count=5):
        return [
            password,
            "DecoyPass123!",
            "DecoyPass456!",
            "DecoyPass789!",
            "DecoyPass000!"
        ], 0

    monkeypatch.setattr(auth, "generate_decoys", fake_generator)

    assert auth.register_honeyword_user(
        username, "RealPass123!"
    ) is True

    result = auth.login_honeyword_user(
        username, "DecoyPass123!"
    )

    assert result == "HONEYWORD_DETECTED"


def test_invalid_password():
    username = "invalid_" + uuid.uuid4().hex

    auth.register_honeyword_user(
        username, "RealPass123!"
    )

    result = auth.login_honeyword_user(
        username, "WrongPassword123!"
    )

    assert result == "INVALID_CREDENTIALS"


def test_nonexistent_user():
    result = auth.login_honeyword_user(
        "nonexistent_" + uuid.uuid4().hex,
        "SomePassword123!"
    )

    assert result == "INVALID_CREDENTIALS"
