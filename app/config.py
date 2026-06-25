"""
App configuration.

VULN (python:S2068 - Hardcoded credentials):
Secrets are hardcoded directly in source instead of loaded from environment
variables or a secrets manager.
"""

DB_HOST = "localhost"
DB_USER = "admin"
DB_PASSWORD = "SuperSecret123!"          # noqa: hardcoded password
API_KEY = "sk_live_51Hh2x9KZqV8aBcDeFgHiJ"  # noqa: hardcoded api key

DEBUG = True
