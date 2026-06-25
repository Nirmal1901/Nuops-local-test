"""
Database access layer.

VULN (python:S3649 - SQL injection):
User-controlled input is concatenated directly into a SQL query string
instead of using parameterized queries / bound parameters.
"""

import sqlite3
from app.config import DB_HOST  # noqa: F401 (kept for context realism)


def get_connection():
    return sqlite3.connect("app.db")


def get_user_by_username(username: str):
    conn = get_connection()
    cursor = conn.cursor()
    # VULNERABLE: string concatenation builds the query with raw user input.
    query = "SELECT id, username, email FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    row = cursor.fetchone()
    conn.close()
    return row


def search_users(search_term: str):
    conn = get_connection()
    cursor = conn.cursor()
    # VULNERABLE: f-string interpolation, same class of bug.
    query = f"SELECT id, username FROM users WHERE username LIKE '%{search_term}%'"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows
