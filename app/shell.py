"""
Shell/system utilities.

VULN (python:S4721 / python:S2076 - OS command injection):
User-controlled input is passed to a shell via os.system / shell=True,
allowing arbitrary command execution through shell metacharacters.
"""

import os
import subprocess


def ping_host(host: str) -> int:
    # VULNERABLE: unsanitized input passed straight to the shell.
    return os.system("ping -c 1 " + host)


def list_directory(path: str) -> str:
    # VULNERABLE: shell=True with string interpolation.
    result = subprocess.run(f"ls -la {path}", shell=True, capture_output=True, text=True)
    return result.stdout
