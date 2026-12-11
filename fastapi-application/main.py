from contextlib import asynccontextmanager

from fastapi import FastAPI

from api import router as api_router

import uvicorn

from core.models import db_helper
from core.settings import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    db_helper.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(api_router, prefix=settings.api_prefix.prefix)


if __name__ == "__main__":
    uvicorn.run("main:app", host=settings.run.host, port=settings.run.port, reload=True)
