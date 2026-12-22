
"""
Unit tests for Affine Cipher.
"""

import unittest

from Affine_Cipher.affine_cipher import (
    encrypt_text,
    decrypt_text,
    validate_keys
)


class AffineCipherTests(unittest.TestCase):

    def test_encrypt_known_message(self):
        result = encrypt_text("AFFINE CIPHER", 5, 8)
        self.assertEqual(result, "IHHWVC SWFRCP")

    def test_decrypt_known_message(self):
        result = decrypt_text("IHHWVC SWFRCP", 5, 8)
        self.assertEqual(result, "AFFINE CIPHER")

    def test_encrypt_decrypt_round_trip(self):
        original = "Hello World! 123"
        encrypted = encrypt_text(original, 5, 8)
        decrypted = decrypt_text(encrypted, 5, 8)

        self.assertEqual(decrypted, original)

    def test_lowercase_preservation(self):
        result = encrypt_text("hello", 5, 8)
        self.assertEqual(result, "rclla")

    def test_non_alphabetic_characters_preserved(self):
        message = "Hello, World! 123 @#"
        encrypted = encrypt_text(message, 5, 8)

        self.assertEqual(encrypted[5:], 
                         ", " + encrypted[7:])

        self.assertEqual(
            ''.join(c for c in encrypted if not c.isalpha()),
            ''.join(c for c in message if not c.isalpha())
        )

    def test_empty_message(self):
        self.assertEqual(encrypt_text("", 5, 8), "")
        self.assertEqual(decrypt_text("", 5, 8), "")

    def test_negative_and_large_keys(self):
        normal = encrypt_text("HELLO", 5, 8)
        modified = encrypt_text("HELLO", 31, 34)

        self.assertEqual(normal, modified)

    def test_valid_modular_inverse(self):
        a, b, inverse = validate_keys(5, 8)

        self.assertEqual(a, 5)
        self.assertEqual(b, 8)
        self.assertEqual(inverse, 21)

        self.assertEqual((a * inverse) % 26, 1)

    def test_invalid_multiplicative_keys(self):
        invalid_keys = [0, 2, 4, 13, 26]

        for key in invalid_keys:
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    validate_keys(key, 8)

    def test_invalid_key_types(self):
        with self.assertRaises(TypeError):
            validate_keys("5", 8)

        with self.assertRaises(TypeError):
            validate_keys(5, 8.5)

        with self.assertRaises(TypeError):
            validate_keys(True, 8)

    def test_invalid_text_type(self):
        with self.assertRaises(TypeError):
            encrypt_text(123, 5, 8)

        with self.assertRaises(TypeError):
            decrypt_text(123, 5, 8)


if __name__ == "__main__":
    unittest.main()
