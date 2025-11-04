from fastapi import FastAPI
from app.core.db import init_db
from app.api.main import api_router


def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    lifespan=lifespan,
    title="Shortener URLs",
    description="Shorten urls easily",
    version="0.0.1",
)


@app.get("/")
async def read_root():
    return {"Hello": "World"}


app.include_router(api_router)
