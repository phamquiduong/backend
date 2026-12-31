import jwt
import pydantic
from fastapi import status

from apps.auth.consts.token_type import TokenType
from apps.auth.error import AuthExc, ErrorCode
from apps.auth.schemas.refresh_token import RefreshTokenPayload
from apps.auth.services import TokenService


async def get_refresh_payload(token_service: TokenService, token: str) -> RefreshTokenPayload:
    try:
        refresh_payload = token_service.decode_refresh_token(token)
    except jwt.ExpiredSignatureError:
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.REFRESH_TOKEN_EXPIRED,
            msg="Token has expired",
            fields={"refresh_token": "Token has expired"},
        )
    except jwt.InvalidSignatureError:
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.REFRESH_SIGNAL_INVALID,
            msg="Invalid token signature",
            fields={"refresh_token": "Invalid token signature"},
        )
    except jwt.InvalidTokenError, pydantic.ValidationError:
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.REFRESH_INVALID,
            msg="Invalid token",
            fields={"refresh_token": "Invalid token"},
        )

    if refresh_payload.type != TokenType.REFRESH:
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.REFRESH_TYPE_REQUIRED,
            msg="Required refresh token",
            fields={"refresh_token": "Invalid token"},
        )

    if await token_service.is_revoked(refresh_payload.jti):
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.REFRESH_REVOKED,
            msg="Token was revoked",
            fields={"refresh_token": "Token was revoked"},
        )

    return refresh_payload
