
"""
Affine Cipher
-------------
Encryption and decryption using modular arithmetic.

Supported alphabet: A-Z (26 characters).
Non-alphabetic characters are preserved.
"""

from math import gcd

ALPHABET_SIZE = 26


def validate_keys(a: int, b: int) -> tuple[int, int, int]:
    """
    Validate and normalize Affine Cipher keys.

    Returns:
        Normalized a, normalized b, modular inverse of a.
    """

    if isinstance(a, bool) or not isinstance(a, int):
        raise TypeError("Key 'a' must be an integer.")

    if isinstance(b, bool) or not isinstance(b, int):
        raise TypeError("Key 'b' must be an integer.")

    # Normalize keys to the range 0-25.
    a = a % ALPHABET_SIZE
    b = b % ALPHABET_SIZE

    # The multiplicative key must be relatively prime to 26.
    if gcd(a, ALPHABET_SIZE) != 1:
        raise ValueError(
            "Invalid key 'a'. It must be coprime with 26."
        )

    # Calculate the modular multiplicative inverse.
    a_inverse = pow(a, -1, ALPHABET_SIZE)

    return a, b, a_inverse


def encrypt_text(text: str, a: int, b: int) -> str:
    """
    Encrypt plaintext using the Affine Cipher.

    E(x) = (a*x + b) mod 26
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    a, b, _ = validate_keys(a, b)

    result = []

    for char in text:

        if 'A' <= char <= 'Z':
            base = ord('A')

            x = ord(char) - base
            encrypted = (a * x + b) % ALPHABET_SIZE

            result.append(chr(base + encrypted))

        elif 'a' <= char <= 'z':
            base = ord('a')

            x = ord(char) - base
            encrypted = (a * x + b) % ALPHABET_SIZE

            result.append(chr(base + encrypted))

        else:
            # Preserve spaces, punctuation, digits and symbols.
            result.append(char)

    return ''.join(result)


def decrypt_text(text: str, a: int, b: int) -> str:
    """
    Decrypt ciphertext using the Affine Cipher.

    D(y) = a_inverse * (y - b) mod 26
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    a, b, a_inverse = validate_keys(a, b)

    result = []

    for char in text:

        if 'A' <= char <= 'Z':
            base = ord('A')

            y = ord(char) - base
            decrypted = (
                a_inverse * (y - b)
            ) % ALPHABET_SIZE

            result.append(chr(base + decrypted))

        elif 'a' <= char <= 'z':
            base = ord('a')

            y = ord(char) - base
            decrypted = (
                a_inverse * (y - b)
            ) % ALPHABET_SIZE

            result.append(chr(base + decrypted))

        else:
            # Preserve non-alphabetic characters.
            result.append(char)

    return ''.join(result)
