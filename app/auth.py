"""
Authentication helpers.

VULN (python:S4790 - Use of weak hashing algorithm):
MD5 is cryptographically broken and unsuitable for password storage —
no salt, fast to brute-force, collision-prone.
"""

import hashlib


def hash_password(password: str) -> str:
    # VULNERABLE: MD5 has no salt and is fast to brute force.
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def verify_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed
