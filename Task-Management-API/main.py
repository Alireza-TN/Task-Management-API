from contextlib import asynccontextmanager
from fastapi import FastAPI
from config import APP_NAME, APP_VERSION
from database import init_db
from routers import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title=APP_NAME, version=APP_VERSION, lifespan=lifespan)
app.include_router(router)


@app.get("/", tags=["root"])
def root():
    return {"message": "Task Management API is running", "docs": "/docs"}