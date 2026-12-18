import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import ORJSONResponse

from api import router as api_router
from api.webhooks import webhook_router
import uvicorn

from core.models import db_helper
from core.config import settings

logging.basicConfig(
    level=settings.logging.log_level_value,
    format=settings.logging.log_format,
)


@asynccontextmanager
async def lifespan(app: FastAPI):

    yield
    db_helper.dispose()


main_app = FastAPI(lifespan=lifespan, webhooks=webhook_router)
main_app.include_router(api_router)


if __name__ == "__main__":
    uvicorn.run(
        "main:main_app", host=settings.run.host, port=settings.run.port, reload=True
    )
