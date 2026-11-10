from sqlalchemy import create_engine
from sqlmodel import SQLModel

engine = create_engine(
    "postgresql+psycopg2://postgres:auzxauzx@localhost:5432/censor",
    echo=True,
)


def init_db():
    from app.database import models  # noqa: F401

    SQLModel.metadata.create_all(engine)