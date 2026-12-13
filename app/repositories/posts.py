from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.post import Post


class PostRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, post_id: int) -> Post | None:
        return self.db.get(Post, post_id)

    def search(self, q: str, category: str, page: int, limit: int):
        stmt = select(Post)
        if q:
            stmt = stmt.where(
                or_(
                    Post.title.contains(q, autoescape=True),
                    Post.content.contains(q, autoescape=True),
                )
            )
        if category:
            stmt = stmt.where(Post.category == category)
        total = self.db.scalar(select(func.count()).select_from(stmt.subquery()))
        pages = max(1, (total + limit - 1) // limit)
        page = min(max(1, page), pages)
        rows = self.db.scalars(
            stmt.order_by(Post.created_at.desc(), Post.id.desc())
            .offset((page - 1) * limit)
            .limit(limit)
        )
        return rows.all(), total, page, pages

    def save(self, post: Post) -> None:
        self.db.add(post)
        self.db.commit()

    def delete(self, post: Post) -> None:
        self.db.delete(post)
        self.db.commit()
