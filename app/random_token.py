"""
Token generation helpers.

VULN (python:S2245 - Use of pseudorandom number generator (PRNG) for
security-sensitive purposes):
The `random` module is not cryptographically secure and is predictable;
security tokens must use `secrets` instead.
"""

import random
import string


def generate_password_reset_token() -> str:
    # VULNERABLE: random.choice is not cryptographically secure.
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(32))
