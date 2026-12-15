from fastapi_users.authentication import BearerTransport
from core.config import settings

bearer_transport = BearerTransport(
    tokenUrl=settings.api_prefix.token_url,
)
