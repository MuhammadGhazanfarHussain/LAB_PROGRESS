# Authentication & Access Control Lab

A beginner-friendly cybersecurity lab using Python, Flask, Flask-Bcrypt, and PyJWT to explore authentication and access-control concepts.

## Current progress

- [x] Set up a Python virtual environment.
- [x] Install Flask, Flask-Bcrypt, and PyJWT.
- [x] Create a Flask application.
- [x] Build a basic `/register` form accepting GET and POST requests.
- [x] Validate that username and password fields are not empty.
- [x] Generate a salted bcrypt password hash.

## Current status and limitations

The current registration route demonstrates form handling and bcrypt hashing only. It does **not** save users to a database yet, and it does not provide login, JWT authentication, or protected routes. The generated hash currently exists only in memory for the duration of the request.

Use fictional test credentials only. Do not submit real passwords or secrets.

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000/register.

The Flask development server is for local learning only. Do not expose it to an untrusted network or use debug mode in production.

## Planned next steps

1. Learn SQLite and persist user records.
2. Verify passwords with Flask-Bcrypt.
3. Implement login and session/token handling.
4. Add JWT creation and verification.
5. Protect routes and test unauthorized access.
6. Document tests and findings.
