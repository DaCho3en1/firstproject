# First Project

A practice backend project using Flask, SQLAlchemy, and Flask-Migrate.

## Setup

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/DaCho3en1/firstproject.git
cd firstproject
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Environment Variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Update the environment variables in `.env` as needed.

- `DATABASE_URL`: Database connection URL.
- `JWT_SECRET`: Secret used for JWT authentication.
- `FLASK_CONFIG`: Application configuration (defaults to development).

The `.env` file is ignored by Git and should not be committed.

## Database Migrations

Apply existing database migrations:

```powershell
python -m flask --app wsgi db upgrade
```

## Running the Application

```powershell
python -m flask --app wsgi run
```

## Health Check

Visit:

http://127.0.0.1:5000/health

Expected response:

```json
{"status": "ok"}
```

Expected HTTP status: `200 OK`.

## Production Server

The application uses Gunicorn in a Linux production environment.

```bash
gunicorn wsgi:app
```