from fastapi import Header
from app.api.schemas import UserContext

async def get_user_context(
    x_user_id: int = Header(..., alias="X-User-Id"),
    x_client_id: int = Header(..., alias="X-Client-Id"),
) -> UserContext:
    return UserContext(user_id=x_user_id, client_id=x_client_id)