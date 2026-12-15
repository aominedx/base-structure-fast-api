from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from api.api_v1.fastapi_users_router import (
    current_active_user,
    current_active_superuser,
)
from core.config import settings
from core.models import User
from core.schemas.user import UserRead

router = APIRouter(
    prefix=settings.api_prefix.v1.messages,
    tags=["Messages"],
)


@router.get("")
def get_user_messages(user: Annotated[User, Depends(current_active_user)]):
    return {
        "messages": ["m1", "m2", "m3", "m4", "m5", "m6", "m7"],
        "user": UserRead.model_validate(user),
    }


@router.get("/secrets")
def get_superuser_messages(user: Annotated[User, Depends(current_active_superuser)]):
    return {
        "secret messages": ["s-m1", "s-m2", "s-m3", "s-m4", "s-m5", "s-m6", "s-m7"],
        "user": UserRead.model_validate(user),
    }
