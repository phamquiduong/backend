import jwt
import pydantic
from fastapi import APIRouter, status

from apps.auth.consts.token_type import TokenType
from apps.auth.depends.token_service import TokenServiceDep
from apps.auth.error import AuthExc, ErrorCode
from apps.auth.schemas.auth import AuthResponse, OAuth2PasswordRequestFormDep, OAuth2PasswordResponse
from apps.auth.schemas.login_with_password import LoginWithPassword
from apps.auth.schemas.logout import Logout
from apps.auth.schemas.renew_token import RenewToken
from apps.user.depends import UserServiceDep
from apps.user.services import UserService
from decorators.protect_response import protect_response
from models.user import User

router = APIRouter(prefix="/auth", tags=["Authentication"])

login_failed_exc = AuthExc(
    status=status.HTTP_400_BAD_REQUEST, code=ErrorCode.LOGIN_FAILED, msg="Incorrect username or password"
)


async def auth_user(user_service: UserService, username: str, password: str) -> User:
    user = await user_service.get_by_username(username)

    if not user:
        raise AuthExc(
            status=status.HTTP_404_NOT_FOUND,
            code=ErrorCode.USERNAME_NOT_FOUND,
            msg="User not found",
            fields={"username": "Username not found"},
        )

    if not user_service.verify_password(user, password=password):
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.PASSWORD_INCORRECT,
            msg="Password is incorrect",
            fields={"password": "Password is incorrect"},
        )

    return user


@router.post("/login")
@protect_response(login_failed_exc)
async def login_with_password(
    request: LoginWithPassword, token_service: TokenServiceDep, user_service: UserServiceDep
) -> AuthResponse:
    user = await auth_user(user_service, username=request.username, password=request.password)
    return token_service.create_auth_response(user)


@router.post("/login/token", include_in_schema=False)
@protect_response(login_failed_exc)
async def oauth2_password_login(
    form_data: OAuth2PasswordRequestFormDep, token_service: TokenServiceDep, user_service: UserServiceDep
) -> OAuth2PasswordResponse:
    user = await auth_user(user_service, username=form_data.username, password=form_data.password)
    return token_service.get_oauth2_response(user)


@router.get("/login/{token}")
async def login_with_token(token: str, token_service: TokenServiceDep, user_service: UserServiceDep) -> AuthResponse:
    sub = await token_service.get_onetime(token)

    if not sub:
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.ONETIME_INVALID,
            msg="Invalid token",
            fields={"token": "Invalid token"},
        )

    user = await user_service.get_by_id(sub)

    if not user:
        raise AuthExc(
            status=status.HTTP_404_NOT_FOUND,
            code=ErrorCode.USER_ID_NOT_FOUND,
            msg="User not found",
            fields={"token": "User id not found"},
        )

    return token_service.create_auth_response(user)


@router.post("/refresh")
async def renew_token(
    request: RenewToken, token_service: TokenServiceDep, user_service: UserServiceDep
) -> AuthResponse:
    try:
        refresh_payload = token_service.decode_refresh_token(request.refresh_token)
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

    user = await user_service.get_by_id(refresh_payload.sub)

    if not user:
        raise AuthExc(
            status=status.HTTP_404_NOT_FOUND,
            code=ErrorCode.USER_ID_NOT_FOUND,
            msg="User not found",
            fields={"refresh_token": "User id not found"},
        )

    if user.version != refresh_payload.version:
        raise AuthExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            code=ErrorCode.REFRESH_VERSION_MISMATCH,
            msg="Token version mismatch",
            fields={"refresh_token": "Token version mismatch"},
        )

    await token_service.revoke(jti=refresh_payload.jti, exp=refresh_payload.exp)

    return token_service.create_auth_response(user)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(request: Logout, token_service: TokenServiceDep) -> None:
    try:
        refresh_payload = token_service.decode_refresh_token(request.refresh_token)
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

    await token_service.revoke(jti=refresh_payload.jti, exp=refresh_payload.exp)
