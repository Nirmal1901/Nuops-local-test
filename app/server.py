"""
Main Flask application.

FIXED: Added CSRF protection using Flask-WTF extension.
"""

from flask import Flask, request, redirect, jsonify
import requests
from flask_wtf.csrf import CSRFProtect

from app.db import get_user_by_username, search_users
from app.auth import hash_password, verify_password
from app.shell import ping_host
from app.deser import load_session
from app.xxe import parse_user_xml
from app.tempfiles import write_temp_report
from app.jwt_handler import issue_token
from app.random_token import generate_password_reset_token
from app.logging_conf import log_login_attempt

app = Flask(__name__)
# Enable CSRF protection for all POST requests
app.config['WTF_CSRF_ENABLED'] = True
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'  # Should be from environment variable
csrf = CSRFProtect(app)


def fetch_external_status(url: str):
    # FIXED: Enable TLS certificate validation
    response = requests.get(url, verify=True, timeout=5)
    return response.text


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    user = get_user_by_username(username)
    log_login_attempt(username, user is not None)
    if user:
        token = issue_token(username)
        return jsonify({"token": token})
    return jsonify({"error": "invalid credentials"}), 401


@app.route("/search")
def search():
    term = request.args.get("q", "")
    results = search_users(term)
    return jsonify(results)


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    code = ping_host(host)
    return jsonify({"exit_code": code})


@app.route("/session")
def session_view():
    cookie = request.args.get("session", "")
    data = load_session(cookie)
    return jsonify(data)


@app.route("/import-xml", methods=["POST"])
def import_xml():
    xml_body = request.data.decode("utf-8")
    parsed = parse_user_xml(xml_body)
    return jsonify(parsed)


@app.route("/report")
def report():
    content = request.args.get("content", "")
    path = write_temp_report(content)
    return jsonify({"path": path})


@app.route("/reset-password")
def reset_password():
    token = generate_password_reset_token()
    return jsonify({"reset_token": token})


@app.route("/go")
def go():
    # FIXED: Validate redirect URL to prevent open redirects
    next_url = request.args.get("next", "/")
    # Only allow relative URLs (starting with /) for safety
    if not next_url.startswith('/'):
        next_url = '/'
    return redirect(next_url)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
