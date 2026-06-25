"""
JWT issuing/verification helpers.

VULN (python:S5659 - Insecure JWT handling):
Hardcoded signing secret, and algorithm is not pinned/allow-listed which
opens the door to algorithm-confusion attacks (e.g. forcing "none").
"""

import jwt

SECRET = "my-jwt-secret-123"  # noqa: hardcoded secret


def issue_token(user_id: str) -> str:
    payload = {"sub": user_id}
    # VULNERABLE: hardcoded secret, no expiry claim.
    return jwt.encode(payload, SECRET, algorithm="HS256")


def verify_token(token: str) -> dict:
    # VULNERABLE: algorithms list not restricted defensively at call site;
    # combined with hardcoded SECRET this is a weak verification setup.
    return jwt.decode(token, SECRET, algorithms=["HS256", "none"])
