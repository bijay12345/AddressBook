from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import create_engine
from app.core.config import settings


engine = create_engine(
    settings.DATABASE_URL,
    echo=False
)


class Base(DeclarativeBase):
    pass


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()