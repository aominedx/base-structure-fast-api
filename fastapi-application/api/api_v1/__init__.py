from fastapi import APIRouter

from api.api_v1 import users
from core.config import settings

router = APIRouter()

router.include_router(users.router)
