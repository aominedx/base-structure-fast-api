from fastapi import FastAPI

from api import router as api_router

import uvicorn

from core.settings import settings

app=FastAPI()
app.include_router(api_router, prefix=settings.api_prefix)


if __name__ == '__main__':
    uvicorn.run("main:app", host=settings.run.host, port=settings.run.port, reload=True)