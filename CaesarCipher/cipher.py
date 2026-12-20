"""Caesar-cipher transformation over printable ASCII characters."""

ASCII_START = 32
ASCII_END = 126
ASCII_SIZE = ASCII_END - ASCII_START + 1  # 95 printable ASCII characters


def _transform(text: str, key: int) -> str:
    """Shift each printable ASCII character by key positions.

    The range wraps around: the character after '~' becomes ' ', and vice versa.
    Spaces and punctuation are transformed too, matching the demonstrated app.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not isinstance(key, int):
        raise TypeError("key must be an integer")

    # Keep the key within the useful range, including for very large/negative keys.
    shift = key % ASCII_SIZE
    result = []

    for character in text:
        code = ord(character)
        if not ASCII_START <= code <= ASCII_END:
            raise ValueError(
                f"Unsupported character {character!r}. "
                "Use printable ASCII characters only (codes 32 to 126)."
            )

        shifted_code = ((code - ASCII_START + shift) % ASCII_SIZE) + ASCII_START
        result.append(chr(shifted_code))

    return "".join(result)


def encrypt_text(plain_text: str, key: int) -> str:
    """Encrypt text by shifting printable ASCII characters forward."""
    return _transform(plain_text, key)


def decrypt_text(cipher_text: str, key: int) -> str:
    """Decrypt text by shifting printable ASCII characters backward."""
    return _transform(cipher_text, -key)
