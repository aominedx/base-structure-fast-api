from typing import TYPE_CHECKING, Annotated

from fastapi import Depends
from fastapi_users.authentication.strategy.db import (
    AccessTokenDatabase,
    DatabaseStrategy,
)

from api.depedendencies.access_tokens import get_access_tokens_db
from core.config import settings

if TYPE_CHECKING:
    from core.models.access_token import AccessToken
    from fastapi_users.authentication.strategy.db import AccessTokenDatabase


def get_database_strategy(
    access_tokens_db: Annotated[
        "AccessTokenDatabase[AccessToken]", Depends(get_access_tokens_db)
    ],
) -> DatabaseStrategy:
    return DatabaseStrategy(
        access_tokens_db,
        lifetime_seconds=settings.access_token.lifetime_seconds,
    )
