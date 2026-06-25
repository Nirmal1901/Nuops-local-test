"""
Temp file helpers.

VULN (python:S5443 - Insecure temporary file creation):
tempfile.mktemp() only returns a name; the file is created later in a
separate step, creating a race condition (TOCTOU) an attacker can exploit.
"""

import tempfile


def write_temp_report(content: str) -> str:
    # VULNERABLE: race condition between name generation and file creation.
    path = tempfile.mktemp(suffix=".txt")
    with open(path, "w") as f:
        f.write(content)
    return path
