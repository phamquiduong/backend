import uuid
from typing import Annotated

import jwt
import pydantic
from fastapi import Depends, status

from apps.auth.consts.bearer_header import BEARER_HEADER
from apps.auth.consts.token_type import TokenType
from apps.auth.depends.token_service import TokenServiceDep
from apps.auth.schemas.auth import Oauth2SchemeDep
from errors.api_exc import APIExc


class _AccessExc(APIExc):
    def __init__(self, msg: str) -> None:
        super().__init__(status=status.HTTP_401_UNAUTHORIZED, msg=msg, headers=BEARER_HEADER)


async def _get_auth_user_id(access_token: Oauth2SchemeDep, token_service: TokenServiceDep) -> uuid.UUID:
    try:
        access_payload = token_service.decode_access_payload(access_token)
    except jwt.ExpiredSignatureError:
        raise _AccessExc(msg="Token has expired")
    except jwt.InvalidSignatureError:
        raise _AccessExc(msg="Invalid token signature")
    except jwt.InvalidTokenError, pydantic.ValidationError:
        raise _AccessExc(msg="Invalid token")

    if access_payload.type != TokenType.ACCESS:
        raise _AccessExc(msg="Required access token")

    return access_payload.sub


AuthUserIdDep = Annotated[uuid.UUID, Depends(_get_auth_user_id)]
