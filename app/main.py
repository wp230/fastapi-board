from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from sqlalchemy.exc import SQLAlchemyError

from app.database import ROOT, Base, engine
from app.routers.posts import router, screen
from app.services.posts import MissingPost


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield
    engine.dispose()


app = FastAPI(title="DevLog", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
app.include_router(router)


@app.exception_handler(MissingPost)
@app.exception_handler(404)
async def missing(request: Request, exc):
    return screen(request, "error", 404, message="기록을 찾을 수 없습니다.")


@app.exception_handler(SQLAlchemyError)
async def database_error(request: Request, exc):
    return screen(
        request,
        "error",
        503,
        message="저장소에 연결할 수 없습니다. 잠시 뒤 다시 시도해 주세요.",
    )
