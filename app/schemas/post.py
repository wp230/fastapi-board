from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PostView:
    id: int
    title: str
    content: str
    category: str
    created_at: datetime
    updated_at: datetime
