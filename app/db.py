"""Small PostgreSQL connection helper for the Atlas application."""
from contextlib import contextmanager
from typing import Iterator

import psycopg
from psycopg import Connection

from app.config import settings


@contextmanager
def get_connection() -> Iterator[Connection]:
    """Open a PostgreSQL connection and close it after use.

    Psycopg's connection context commits on success and rolls back on error.
    The connection is closed when the context exits.
    """
    with psycopg.connect(settings.database_url) as connection:
        yield connection


def check_database_connection() -> bool:
    """Return True when PostgreSQL responds to a simple query."""
    with get_connection() as connection:
        connection.execute("SELECT 1")
    return True
