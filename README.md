# Address Book API

FastAPI + SQLite Address Book API

## Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- Pytest

I skipped the migrations using alembic since the minimal application only has one table and doesn't need additional configs for alembic.

Run

uvicorn app.main:app --reload