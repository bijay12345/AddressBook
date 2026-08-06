# Address Book API

FastAPI + SQLite Address Book API

## Tech Stack

- FastAPI
- SQLAlchemy
- SQLite

I skipped the migrations using alembic since the minimal application only has one table and doesn't need additional configs for alembic.

## Configure the application

CREATE AND ACTIVATE A Virtual Environment

- python -m venv venv
- venv\Scripts\activate
- pip install -r requirements.txt
  This will install all the dependencies

## Create a file named .env

## Copy all the content from .env.example and replace the values accordingly

RUN
uvicorn app.main:app --reload

This will start your development server
