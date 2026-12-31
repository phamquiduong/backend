import jwt
import pydantic
from fastapi import APIRouter, status

from apps.auth.consts.token_type import TokenType
from apps.auth.depends.token_service import TokenServiceDep
from apps.auth.helpers.auth import auth_user
from apps.auth.schemas.auth import AuthResponse, OAuth2PasswordRequestFormDep, OAuth2PasswordResponse
from apps.auth.schemas.login_with_password import LoginWithPassword
from apps.auth.schemas.logout import Logout
from apps.auth.schemas.renew_token import RenewToken
from apps.user.depends import UserServiceDep
from decorators.protect_response import protect_response
from errors.api_exc import APIExc

router = APIRouter(prefix="/auth", tags=["Authentication"])

_LOGIN_FAILED_EXC = APIExc(status=status.HTTP_400_BAD_REQUEST, msg="Incorrect username or password")


class _RefreshExc(APIExc):
    def __init__(self, msg: str) -> None:
        super().__init__(status=status.HTTP_422_UNPROCESSABLE_CONTENT, msg=msg, fields={"refresh_token": msg})


@router.post("/login")
@protect_response(_LOGIN_FAILED_EXC)
async def login_with_password(
    request: LoginWithPassword, token_service: TokenServiceDep, user_service: UserServiceDep
) -> AuthResponse:
    user = await auth_user(user_service, username=request.username, password=request.password)
    return token_service.create_auth_response(user)


@router.post("/login/token", include_in_schema=False)
@protect_response(_LOGIN_FAILED_EXC)
async def oauth2_password_login(
    form_data: OAuth2PasswordRequestFormDep, token_service: TokenServiceDep, user_service: UserServiceDep
) -> OAuth2PasswordResponse:
    user = await auth_user(user_service, username=form_data.username, password=form_data.password)
    return token_service.get_oauth2_response(user)


@router.get("/login/{token}")
async def login_with_token(token: str, token_service: TokenServiceDep, user_service: UserServiceDep) -> AuthResponse:
    sub = await token_service.get_onetime(token)

    if not sub:
        raise APIExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT, msg="Invalid token", fields={"token": "Invalid token"}
        )

    user = await user_service.get_by_id(sub)

    if not user:
        raise APIExc(status=status.HTTP_404_NOT_FOUND, msg="User not found", fields={"token": "User id not found"})

    return token_service.create_auth_response(user)


@router.post("/refresh")
async def renew_token(
    request: RenewToken, token_service: TokenServiceDep, user_service: UserServiceDep
) -> AuthResponse:
    try:
        refresh_payload = token_service.decode_refresh_token(request.refresh_token)
    except jwt.ExpiredSignatureError:
        raise _RefreshExc(msg="Token has expired")
    except jwt.InvalidSignatureError:
        raise _RefreshExc(msg="Invalid token signature")
    except jwt.InvalidTokenError, pydantic.ValidationError:
        raise _RefreshExc(msg="Invalid token")

    if refresh_payload.type != TokenType.REFRESH:
        raise _RefreshExc(msg="Required refresh token")

    if await token_service.is_revoked(refresh_payload.jti):
        raise _RefreshExc(msg="Token was revoked")

    user = await user_service.get_by_id(refresh_payload.sub)

    if not user:
        raise _RefreshExc(msg="User not found")

    if user.version != refresh_payload.version:
        raise _RefreshExc("Token version mismatch")

    await token_service.revoke(jti=refresh_payload.jti, exp=refresh_payload.exp)

    return token_service.create_auth_response(user)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(request: Logout, token_service: TokenServiceDep) -> None:
    try:
        refresh_payload = token_service.decode_refresh_token(request.refresh_token)
    except jwt.InvalidTokenError, pydantic.ValidationError:
        raise _RefreshExc(msg="Invalid token")

    if refresh_payload.type != TokenType.REFRESH:
        raise _RefreshExc(msg="Required refresh token")

    await token_service.revoke(jti=refresh_payload.jti, exp=refresh_payload.exp)
