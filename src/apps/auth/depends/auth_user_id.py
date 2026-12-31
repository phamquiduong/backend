import uuid
from typing import Annotated

from fastapi import Depends

from apps.auth.depends.token_service import TokenServiceDep
from apps.auth.helpers.access import get_access_token_payload
from apps.auth.schemas.auth import Oauth2SchemeDep


async def get_auth_user_id(access_token: Oauth2SchemeDep, token_service: TokenServiceDep) -> uuid.UUID:
    access_payload = get_access_token_payload(token_service, token=access_token)
    return access_payload.sub


AuthUserIdDep = Annotated[uuid.UUID, Depends(get_auth_user_id)]
