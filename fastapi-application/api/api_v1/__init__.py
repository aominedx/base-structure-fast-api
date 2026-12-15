from fastapi import APIRouter

from api.api_v1 import users

from .auth import router as auth_router

router = APIRouter()

router.include_router(users.router)
router.include_router(auth_router)
