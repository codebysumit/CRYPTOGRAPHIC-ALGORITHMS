"""Input validation helpers used by the interactive application."""

from cipher import ASCII_START, ASCII_END


def validate_message(message: str) -> str:
    """Return the message if it contains only printable ASCII characters."""
    if message == "":
        raise ValueError("Message cannot be empty.")

    for character in message:
        code = ord(character)
        if not ASCII_START <= code <= ASCII_END:
            raise ValueError(
                f"Character {character!r} is not supported. "
                "Use printable ASCII only (letters, digits, spaces and punctuation)."
            )

    return message


def parse_key(value: str) -> int:
    """Convert a key string to an integer or raise a clear error."""
    try:
        return int(value.strip())
    except (ValueError, AttributeError) as exc:
        raise ValueError("Key must be a whole number, for example 3 or 24.") from exc


def validate_choice(value: str) -> str:
    """Validate the main-menu selection."""
    choice = value.strip()
    if choice not in {"1", "2", "3"}:
        raise ValueError("Choose 1, 2 or 3.")
    return choice
