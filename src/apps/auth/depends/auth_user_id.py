import uuid
from typing import Annotated

import jwt
import pydantic
from fastapi import Depends, status

from apps.auth.consts.bearer_header import BEARER_HEADER
from apps.auth.consts.token_type import TokenType
from apps.auth.depends.token_service import TokenServiceDep
from apps.auth.error import AuthExc, ErrorCode
from apps.auth.schemas.auth import Oauth2SchemeDep


async def get_auth_user_id(token: Oauth2SchemeDep, token_service: TokenServiceDep) -> uuid.UUID:
    try:
        access_payload = token_service.decode_access_payload(token)
    except jwt.ExpiredSignatureError:
        raise AuthExc(
            status=status.HTTP_401_UNAUTHORIZED,
            code=ErrorCode.ACCESS_TOKEN_EXPIRED,
            msg="Token has expired",
            headers=BEARER_HEADER,
        )
    except jwt.InvalidSignatureError:
        raise AuthExc(
            status=status.HTTP_401_UNAUTHORIZED,
            code=ErrorCode.ACCESS_SIGNAL_INVALID,
            msg="Invalid token signature",
            headers=BEARER_HEADER,
        )
    except jwt.InvalidTokenError, pydantic.ValidationError:
        raise AuthExc(
            status=status.HTTP_401_UNAUTHORIZED,
            code=ErrorCode.ACCESS_INVALID,
            msg="Invalid token",
            headers=BEARER_HEADER,
        )

    if access_payload.type != TokenType.ACCESS:
        raise AuthExc(
            status=status.HTTP_401_UNAUTHORIZED,
            code=ErrorCode.ACCESS_TYPE_REQUIRED,
            msg="Required access token",
            headers=BEARER_HEADER,
        )

    return access_payload.sub


AuthUserIdDep = Annotated[uuid.UUID, Depends(get_auth_user_id)]
