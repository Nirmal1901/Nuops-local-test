"""
Temp file helpers.

VULN (python:S5443 - Insecure temporary file creation):
tempfile.mktemp() only returns a name; the file is created later in a
separate step, creating a race condition (TOCTOU) an attacker can exploit.
"""

import tempfile


def write_temp_report(content: str) -> str:
    # FIXED: Use TemporaryFile to avoid race condition
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(content)
        return f.name
