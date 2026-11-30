"""Keyed monoalphabetic substitution cipher for educational demonstration.

This is a classical substitution cipher, not modern secure cryptography.
It transforms ASCII A-Z letters and preserves case, punctuation, spaces,
digits, and non-ASCII characters.
"""
from __future__ import annotations

import hashlib
import random
import string

ALPHABET = string.ascii_uppercase
ALGORITHM_NAME = "KEYED-MONOALPHABETIC-SUBSTITUTION"


class CipherKeyError(ValueError):
    """Raised when a cipher key is missing or invalid."""


def _build_substitution(key: str) -> tuple[dict[str, str], dict[str, str]]:
    if not isinstance(key, str) or not key.strip():
        raise CipherKeyError("A non-empty secret key is required.")
    seed_material = ("classroom-substitution-v1:" + key).encode("utf-8")
    seed = int.from_bytes(hashlib.sha256(seed_material).digest(), "big")
    shuffled = list(ALPHABET)
    random.Random(seed).shuffle(shuffled)
    forward = dict(zip(ALPHABET, shuffled))
    reverse = {cipher_char: plain_char for plain_char, cipher_char in forward.items()}
    return forward, reverse


def encrypt(plaintext: str, key: str) -> str:
    """Encrypt text using the key-derived substitution alphabet."""
    if not isinstance(plaintext, str):
        raise TypeError("Plaintext must be a string.")
    forward, _ = _build_substitution(key)
    output = []
    for char in plaintext:
        upper = char.upper()
        if len(char) == 1 and upper in forward:
            mapped = forward[upper]
            output.append(mapped if char.isupper() else mapped.lower())
        else:
            output.append(char)
    return "".join(output)


def decrypt(ciphertext: str, key: str) -> str:
    """Decrypt text using the same secret key."""
    if not isinstance(ciphertext, str):
        raise TypeError("Ciphertext must be a string.")
    _, reverse = _build_substitution(key)
    output = []
    for char in ciphertext:
        upper = char.upper()
        if len(char) == 1 and upper in reverse:
            mapped = reverse[upper]
            output.append(mapped if char.isupper() else mapped.lower())
        else:
            output.append(char)
    return "".join(output)
