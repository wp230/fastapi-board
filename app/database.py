import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

ROOT = Path(__file__).resolve().parent
DB_PATH = Path(os.getenv("DEVLOG_DB", ROOT.parent / "database.db")).resolve()
engine = create_engine(
    f"sqlite:///{DB_PATH.as_posix()}", connect_args={"check_same_thread": False}
)


class Base(DeclarativeBase):
    pass


def get_db():
    with Session(engine, expire_on_commit=False) as session:
        yield session
