import secrets
import string


def generate_decoys(real_password: str, count: int = 5):
    """
    Generate password candidates containing one real password
    and several decoy passwords.

    Returns:
        candidates: Shuffled list of password candidates.
        real_index: Position of the genuine password.
    """

    if not real_password:
        raise ValueError("Password cannot be empty.")

    if count < 2:
        raise ValueError("At least two candidates are required.")

    if any(char not in string.ascii_letters + string.digits + string.punctuation
           for char in real_password):
        raise ValueError("Only printable ASCII passwords are supported.")

    # Count the character categories in the real password.
    categories = {
        "lowercase": (string.ascii_lowercase, 0),
        "uppercase": (string.ascii_uppercase, 0),
        "digits": (string.digits, 0),
        "symbols": (string.punctuation, 0)
    }

    for char in real_password:
        for category, (characters, category_count) in categories.items():
            if char in characters:
                categories[category] = (
                    characters,
                    category_count + 1
                )
                break

    def create_decoy():
        characters = []

        for character_set, category_count in categories.values():
            for _ in range(category_count):
                characters.append(secrets.choice(character_set))

        secrets.SystemRandom().shuffle(characters)
        return "".join(characters)

    # Generate unique decoy passwords.
    candidates = [real_password]
    existing = {real_password}

    while len(candidates) < count:
        decoy = create_decoy()

        if decoy not in existing:
            candidates.append(decoy)
            existing.add(decoy)

    # Shuffle candidates so the real password is not always first.
    secrets.SystemRandom().shuffle(candidates)

    real_index = candidates.index(real_password)

    return candidates, real_index
