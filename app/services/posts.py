from app.models.post import Post
from app.repositories.posts import PostRepository
from app.schemas.post import PostView

CATEGORIES = ("Python", "Backend", "Database", "Linux", "Git", "Algorithm", "기타")


class MissingPost(Exception):
    pass


def view(row: Post) -> PostView:
    return PostView(
        row.id, row.title, row.content, row.category, row.created_at, row.updated_at
    )


class PostService:
    def __init__(self, repo: PostRepository):
        self.repo = repo

    def _find(self, post_id: int) -> Post:
        post = self.repo.get(post_id) if 0 < post_id < 2**63 else None
        if post is None:
            raise MissingPost
        return post

    def detail(self, post_id: int) -> PostView:
        return view(self._find(post_id))

    def listing(self, q="", category="", page=1, limit=10):
        rows, total, current, pages = self.repo.search(q.strip(), category, page, limit)
        return dict(
            posts=[view(row) for row in rows], total=total, page=current, pages=pages
        )

    def save(
        self, title: str, content: str, category: str, post_id: int | None = None
    ) -> int:
        post = self._find(post_id) if post_id is not None else Post()
        title, content = title.strip(), content.strip()
        if not title or len(title) > 100:
            raise ValueError("제목을 1~100자로 입력해 주세요.")
        if not content:
            raise ValueError("내용을 입력해 주세요.")
        if category not in CATEGORIES:
            raise ValueError("목록에서 카테고리를 선택해 주세요.")
        post.title, post.content, post.category = title, content, category
        self.repo.save(post)
        return post.id

    def delete(self, post_id: int):
        self.repo.delete(self._find(post_id))
