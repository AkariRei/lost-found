"""Ensure the two databases exist in the portable local PostgreSQL cluster."""

import psycopg
from psycopg import sql
from sqlalchemy.engine import make_url

from app.config import get_settings


def main() -> None:
    settings = get_settings()
    if not settings.test_database_url:
        raise RuntimeError("TEST_DATABASE_URL is required for the portable setup.")
    main_url = make_url(settings.database_url)
    test_url = make_url(settings.test_database_url)
    for target in (main_url, test_url):
        if target.host != "127.0.0.1" or target.port != 55432 or target.database not in {"campus", "campus_test"}:
            raise RuntimeError("The portable launcher expects its local PostgreSQL cluster.")

    for target in (main_url, test_url):
        admin_url = target.set(drivername="postgresql", database="postgres").render_as_string(hide_password=False)
        with psycopg.connect(admin_url, autocommit=True) as connection:
            if connection.execute("SELECT 1 FROM pg_database WHERE datname = %s", (target.database,)).fetchone() is None:
                connection.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(target.database)))


if __name__ == "__main__":
    main()
