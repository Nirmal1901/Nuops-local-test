"""
Authentication helpers.

FIXED: Use bcrypt for secure password hashing with salt and appropriate work factor.
"""

import bcrypt


def hash_password(password: str) -> str:
    # FIXED: Use bcrypt which is cryptographically secure, includes salt, and is slow to brute force
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")


def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))
