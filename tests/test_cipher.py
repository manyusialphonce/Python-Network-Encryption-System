import unittest
from secure_messenger.cipher import encrypt, decrypt, CipherKeyError


class SubstitutionCipherTests(unittest.TestCase):
    def test_round_trip_mixed_text(self):
        original = "Network Security Class 2026! Habari, dunia."
        encrypted = encrypt(original, "Classroom-Key-2026")
        self.assertNotEqual(encrypted, original)
        self.assertEqual(decrypt(encrypted, "Classroom-Key-2026"), original)

    def test_same_key_is_deterministic(self):
        self.assertEqual(encrypt("HELLO", "same-key"), encrypt("HELLO", "same-key"))

    def test_different_key_changes_ciphertext(self):
        self.assertNotEqual(encrypt("HELLO WORLD", "first-key"), encrypt("HELLO WORLD", "second-key"))

    def test_empty_key_rejected(self):
        with self.assertRaises(CipherKeyError):
            encrypt("HELLO", "  ")

    def test_non_ascii_and_punctuation_preserved(self):
        text = "Habari! Jambo 123 — café."
        self.assertEqual(decrypt(encrypt(text, "key-123"), "key-123"), text)


if __name__ == "__main__":
    unittest.main()
