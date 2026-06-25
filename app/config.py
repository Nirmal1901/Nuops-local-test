"""
App configuration.

FIXED: Credentials loaded from environment variables instead of hardcoded values.
"""

import os

DB_HOST = "localhost"
DB_USER = "admin"
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
API_KEY = os.environ.get("API_KEY", "")

DEBUG = True
