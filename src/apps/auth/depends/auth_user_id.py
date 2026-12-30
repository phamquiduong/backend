import uuid
from typing import Annotated

from fastapi import Depends

from apps.auth.depends.auth_service import AuthServiceDep
from apps.auth.schemas.auth import Oauth2SchemeDep


async def get_auth_user_id(token: Oauth2SchemeDep, auth_service: AuthServiceDep) -> uuid.UUID:
    access_payload = auth_service.decode_access_payload(token)
    return access_payload.sub


AuthUserIdDep = Annotated[uuid.UUID, Depends(get_auth_user_id)]
