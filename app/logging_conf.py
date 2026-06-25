"""
Logging configuration/helpers.

VULN (python:S5145 - Log injection):
User-controlled input is written to logs without sanitization, allowing
log forging / injection of fake log entries (e.g. via newlines/control chars).
"""

import logging

logger = logging.getLogger("app")
logging.basicConfig(level=logging.INFO)


def log_login_attempt(username: str, success: bool):
    # VULNERABLE: username is attacker-controlled and logged verbatim,
    # allowing newline injection to forge additional fake log lines.
    status = "SUCCESS" if success else "FAILURE"
    logger.info("Login attempt for user=%s status=%s" % (username, status))
