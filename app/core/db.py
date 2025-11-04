from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine

DATABASE_URL = "sqlite:///./short_url.db"

engine = create_engine(
    DATABASE_URL,
    echo=True,
    future=True,
)


def get_db() -> Generator:
    with Session(engine) as session:
        yield session


def init_db():
    SQLModel.metadata.create_all(engine)


SessionDep = Annotated[Session, Depends(get_db)]
