from typing import Annotated

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import ROOT, get_db
from app.repositories.posts import PostRepository
from app.services.posts import CATEGORIES, PostService

router = APIRouter()
templates = Jinja2Templates(directory=ROOT / "templates")
templates.env.globals["categories"] = CATEGORIES


def service(db: Session = Depends(get_db)):
    return PostService(PostRepository(db))


Posts = Annotated[PostService, Depends(service)]


def screen(request, name, status=200, **context):
    return templates.TemplateResponse(
        request=request, name=name + ".html", context=context, status_code=status
    )


@router.get("/")
def home(request: Request, posts: Posts):
    return screen(request, "home", **posts.listing(limit=5))


@router.get("/posts")
def listing(
    request: Request, posts: Posts, q: str = "", category: str = "", page: int = 1
):
    return screen(
        request, "list", q=q, category=category, **posts.listing(q, category, page)
    )


@router.get("/posts/new")
def create_form(request: Request):
    return screen(request, "form", post={})


@router.get("/posts/{post_id:int}")
def detail(request: Request, posts: Posts, post_id: int):
    return screen(request, "detail", post=posts.detail(post_id))


@router.get("/posts/{post_id:int}/edit")
def edit_form(request: Request, posts: Posts, post_id: int):
    return screen(request, "form", post=posts.detail(post_id))


def submit(request, posts, title, content, category, post_id=None):
    try:
        saved = posts.save(title, content, category, post_id)
    except ValueError as error:
        values = dict(id=post_id, title=title, content=content, category=category)
        return screen(request, "form", 422, post=values, error=str(error))
    state = "edited" if post_id else "created"
    # 상세 화면을 GET으로 열어 새로고침 시 폼 재전송을 막는다.
    return RedirectResponse(f"/posts/{saved}?done={state}", status_code=303)


@router.post("/posts")
def create(
    request: Request,
    posts: Posts,
    title: str = Form(""),
    content: str = Form(""),
    category: str = Form(""),
):
    return submit(request, posts, title, content, category)


@router.post("/posts/{post_id:int}/edit")
def edit(
    request: Request,
    posts: Posts,
    post_id: int,
    title: str = Form(""),
    content: str = Form(""),
    category: str = Form(""),
):
    return submit(request, posts, title, content, category, post_id)


@router.post("/posts/{post_id:int}/delete")
def delete(posts: Posts, post_id: int):
    posts.delete(post_id)
    return RedirectResponse("/posts?done=deleted", status_code=303)
