from collections.abc import Iterator
from functools import lru_cache
from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from app.config import get_settings, postgres_url


@lru_cache
def get_engine() -> Engine:
    return create_engine(postgres_url(get_settings().database_url), pool_pre_ping=True)


def get_db() -> Iterator[Session]:
    with Session(get_engine(), expire_on_commit=False) as session:
        yield session


DB = Annotated[Session, Depends(get_db)]
