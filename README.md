# Security Findings API

This Flask API will help analysts track security findings on each device until they verify the fix.

**Current status:** The Flask app factory loads configuration, connects SQLAlchemy, and registers the `security_findings` blueprint. The database models and API endpoints are not implemented yet.

## Setup

1. Clone the repository and enter the project folder. In the hosted Linux workspace, use the provided certificate bundle if available.

   ```bash
   if [ -n "${SSL_CERT_FILE:-}" ]; then
       export GIT_SSL_CAINFO="$SSL_CERT_FILE"
   fi
   git clone https://github.com/redbird072/backend-project.git
   cd backend-project
   ```

2. Create and activate a virtual environment using Python 3.12.

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the pinned dependencies.

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create a development `.env` from the template with a fresh JWT secret. Run this once per clone. It won't overwrite an existing `.env`.

   ```bash
   python - <<'PY'
   import os
   import secrets
   from pathlib import Path

   os.umask(0o077)
   template = Path(".env.example").read_text()
   with open(".env", "x") as env:
       env.write(template.replace("JWT_SECRET=change-me", "JWT_SECRET=" + secrets.token_hex(32)))
   PY
   ```

5. Check that Flask can load the app.

   ```bash
   python -m flask --app app routes
   ```

   Expect only the built-in `static` endpoint. If you see it, the app loaded successfully.

6. Start the Flask development server.

   ```bash
   python -m flask --app app run
   ```

   Look for `Running on http://127.0.0.1:5000`. The app has no route at `/` yet, so a 404 there is expected. Press Ctrl+C to stop the server.

## Environment variables

Git tracks `.env.example` as a template and ignores `.env`, the local file created during Setup. Edit `.env` in the project root and restart Flask to apply changes. Values already set in your shell take precedence.

- `APP_ENV` selects the app configuration. The template sets `development`, but the app has no default. Use `testing` for tests or `production` for deployment.
- `JWT_SECRET` is the secret reserved for signing JWTs. It has no default. Setup generates one for local use. Generate a separate secret for each environment. The app rejects blank values and `change-me`.
- `DATABASE_URL` tells SQLAlchemy which database to use. In development, omit it to use `sqlite:///dev.db`, which points to `instance/dev.db`. Set it to use a different database. Testing and production require an explicit URL; use a separate database for tests.

## Database migrations

You can run the app without migrations at this stage. Once there are database models, use Flask-Migrate and Alembic to track schema changes. From the project root, activate the virtual environment and configure `.env` as described in Setup.

1. Run `export FLASK_APP=app` in your terminal.
2. If the project has no `migrations/` directory yet, run `flask db init` once. If you cloned an existing migration history, skip to step 4.
3. After changing a model, make sure the app imports it. Run `flask db migrate -m "Describe the schema change"` with a specific message, then review the generated script in `migrations/versions/`.
4. Run `flask db upgrade` to apply pending migrations, then `flask db current` to see the database revision.
