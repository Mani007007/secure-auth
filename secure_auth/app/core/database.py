from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session

from collections.abc import Generator


from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    with SessionLocal() as db:
        yield db
