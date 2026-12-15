from fastapi import APIRouter
from core.config import settings
from api.api_v1.fastapi_users_router import fastapi_users
from api.dependencies.authentication.backend import authentication_backend

router = APIRouter(
    prefix=settings.api_prefix.v1.auth,
    tags=["Auth"],
)
router.include_router(
    router=fastapi_users.get_auth_router(backend=authentication_backend),
)
