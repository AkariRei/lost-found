from pathlib import Path
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session
from sqlalchemy.schema import CreateSchema, DropSchema

from app.config import get_settings, postgres_url
from app.database import get_db
from app.main import app


@pytest.fixture(scope="session")
def test_engine():
    settings = get_settings()
    if not settings.test_database_url:
        pytest.fail("Set TEST_DATABASE_URL to a separate PostgreSQL database.")
    test_url = postgres_url(settings.test_database_url)
    if make_url(test_url).database == make_url(settings.database_url).database:
        pytest.fail("Use a different database name for TEST_DATABASE_URL.")

    schema = "test_" + uuid4().hex
    admin = create_engine(test_url)
    with admin.begin() as connection:
        connection.execute(CreateSchema(schema))
    engine = create_engine(test_url, connect_args={"options": "-csearch_path=" + schema})
    try:
        config = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
        with engine.connect() as connection:
            config.attributes["connection"] = connection
            command.upgrade(config, "head")
        yield engine
    finally:
        engine.dispose()
        with admin.begin() as connection:
            connection.execute(DropSchema(schema, cascade=True))
        admin.dispose()


@pytest.fixture
def client(test_engine):
    def isolated_session():
        with Session(test_engine, expire_on_commit=False) as session:
            yield session

    with test_engine.begin() as connection:
        connection.execute(text("TRUNCATE reports, claims, items, users, dropoff_points RESTART IDENTITY"))
    app.dependency_overrides[get_db] = isolated_session
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
