from datetime import datetime, timedelta, timezone

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def now_kst() -> datetime:
    return datetime.now(timezone(timedelta(hours=9))).replace(tzinfo=None)


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    content: Mapped[str]
    category: Mapped[str] = mapped_column(String(30))
    created_at: Mapped[datetime] = mapped_column(default=now_kst)
    updated_at: Mapped[datetime] = mapped_column(default=now_kst, onupdate=now_kst)
