"""
Session/object deserialization helpers.

VULN (Insecure deserialization - pickle on untrusted input):
pickle.loads executes arbitrary code embedded in the byte stream during
deserialization. Never unpickle data from an untrusted source.
"""

import pickle
import base64


def load_session(session_cookie: str):
    # VULNERABLE: deserializing attacker-controlled data with pickle.
    raw = base64.b64decode(session_cookie)
    return pickle.loads(raw)


def save_session(data: dict) -> str:
    raw = pickle.dumps(data)
    return base64.b64encode(raw).decode("utf-8")
