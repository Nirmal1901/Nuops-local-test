"""
Token generation helpers.

FIXED: Use secrets module for cryptographically secure random token generation.
"""

import secrets
import string


def generate_password_reset_token() -> str:
    # FIXED: Use secrets.choice which is cryptographically secure
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(32))
