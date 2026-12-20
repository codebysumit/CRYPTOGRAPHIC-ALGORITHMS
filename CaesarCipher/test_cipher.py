"""Small built-in tests for the CaesarCipher logic."""

import unittest

from cipher import decrypt_text, encrypt_text


class CaesarCipherTests(unittest.TestCase):
    def test_encrypt_and_decrypt_round_trip(self):
        original = "I Love Caesar Cipher"
        encrypted = encrypt_text(original, 24)
        self.assertEqual(decrypt_text(encrypted, 24), original)

    def test_spaces_and_punctuation_are_shifted(self):
        self.assertEqual(encrypt_text("A z!", 1), "B!{\"")

    def test_key_wraps_at_95_printable_characters(self):
        self.assertEqual(encrypt_text("Hello", 95), "Hello")
        self.assertEqual(encrypt_text("Hello", 96), encrypt_text("Hello", 1))

    def test_non_printable_or_unicode_input_is_rejected(self):
        with self.assertRaises(ValueError):
            encrypt_text("hello\nthere", 3)
        with self.assertRaises(ValueError):
            encrypt_text("hello 😊", 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
