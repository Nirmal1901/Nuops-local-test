# vuln-test-app

A small, intentionally vulnerable Flask app for testing a SonarQube → AI-agent → GitHub PR
auto-remediation pipeline (nuops-style). Every vulnerability below maps to a real, common
SonarQube Python rule so a real SonarQube scan will flag it — this is not a toy/simulated
scan, it's designed to trigger actual findings.

⚠️ **Do not deploy this anywhere reachable.** It is deliberately insecure.

## Planted vulnerabilities (by file)

| # | File | Line(ish) | SonarQube rule (Python) | Issue |
|---|------|-----------|--------------------------|-------|
| 1 | `app/config.py` | 4-7 | `python:S2068` | Hardcoded credentials (DB password, API key) |
| 2 | `app/db.py` | 14 | `python:S3649` | SQL injection via string concatenation |
| 3 | `app/auth.py` | 9 | `python:S4790` | Insecure hashing (MD5) for password storage |
| 4 | `app/shell.py` | 8 | `python:S4721` / `python:S2076` | OS command injection via `os.system` |
| 5 | `app/deser.py` | 7 | `python:S5135` / pickle deserialization | Insecure deserialization (`pickle.loads` on user input) |
| 6 | `app/xxe.py` | 9 | `python:S2755` | XML external entity (XXE) injection via `xml.etree` |
| 7 | `app/tempfiles.py` | 6 | `python:S5443` | Insecure use of `tempfile.mktemp` (race condition) |
| 8 | `app/jwt_handler.py` | 10 | `python:S5659` | JWT signed/verified with `none`/weak algorithm, hardcoded secret |
| 9 | `app/random_token.py` | 5 | `python:S2245` | Use of non-cryptographic `random` for security token |
| 10 | `app/server.py` | 12 | `python:S4830` / `python:S4423` | TLS verification disabled (`verify=False`) |
| 11 | `app/server.py` | 28 | `python:S5146` | Open redirect via unvalidated `request.args` |
| 12 | `app/logging_conf.py` | 11 | `python:S5145` | Log injection (unsanitized user input into logs) |

## How to use this with your pipeline

1. Push this repo to GitHub (a fresh public/private repo works fine).
2. Add `sonar.links.scm=https://github.com/<you>/<repo>` to `sonar-project.properties` (included).
3. Run a SonarQube scan against it (`sonar-scanner` or your CI step) — pointed at your SonarQube instance.
4. Let the webhook fire into your nuops bot, or trigger the pipeline manually for the project key.
5. Watch the agent open a PR — then diff the PR against `app/` to validate each fix:
   - hardcoded secret → moved to env var / removed
   - SQL injection → parameterized query
   - MD5 → `hashlib.pbkdf2_hmac` / `bcrypt`/`argon2`
   - `os.system` → `subprocess.run([...], shell=False)` with no string interpolation
   - `pickle.loads` → `json.loads` or signed/whitelisted deserialization
   - XML parsing → `defusedxml` or disabled external entities
   - `tempfile.mktemp` → `tempfile.mkstemp`
   - JWT → proper algorithm allow-list + secret from env
   - `random` → `secrets` module
   - `verify=False` → removed / `verify=True`
   - open redirect → validate against an allow-list
   - log injection → sanitize/escape before logging

## Files

```
app/
  __init__.py
  config.py          # hardcoded secrets
  db.py              # SQL injection
  auth.py            # weak hashing
  shell.py           # command injection
  deser.py           # insecure deserialization
  xxe.py             # XXE
  tempfiles.py       # insecure temp file
  jwt_handler.py      # weak JWT handling
  random_token.py    # weak randomness
  server.py          # Flask app: SSRF/TLS bypass + open redirect
  logging_conf.py    # log injection
requirements.txt
sonar-project.properties
```
