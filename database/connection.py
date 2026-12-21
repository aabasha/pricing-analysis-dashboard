import os

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


def get_database_url() -> str:
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE URL is not configured")

    return database_url


def create_database_engine() -> Engine:
    database_url = get_database_url()

    engine = create_engine(
        database_url,
        pool_pre_ping=True
    )

    return engine
