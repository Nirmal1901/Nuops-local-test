"""
Logging configuration/helpers.

FIXED: Sanitize username input to prevent log injection attacks.
"""

import logging

logger = logging.getLogger("app")
logging.basicConfig(level=logging.INFO)


def log_login_attempt(username: str, success: bool):
    # FIXED: Sanitize username to prevent newline injection
    sanitized_username = username.replace('\n', ' ').replace('\r', ' ')
    status = "SUCCESS" if success else "FAILURE"
    logger.info("Login attempt for user=%s status=%s" % (sanitized_username, status))
