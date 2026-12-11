from pathlib import Path

from pydantic import BaseModel, PostgresDsn
from pydantic_settings import BaseSettings


class RunConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8080


class ApiPrefix(BaseModel):
    prefix: str = "/api"


class Settings(BaseSettings):
    run: RunConfig = RunConfig()
    api_prefix: ApiPrefix = ApiPrefix()
    db: DatabaseConfig


class DatabaseConfig(BaseModel):
    url: PostgresDsn
    echo: bool = (False,)
    echo_pool: bool = (False,)
    pool_size: int = (50,)
    max_overflow: int = (10,)


settings = Settings()
