from fastapi import APIRouter, status

from apps.auth.depends.token_service import TokenServiceDep
from apps.auth.error import AuthExc, ErrorCode
from apps.auth.schemas.auth import AuthResponse, OAuth2PasswordRequestFormDep, OAuth2PasswordResponse
from apps.auth.schemas.login_with_password import LoginWithPassword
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


@router.post("/token", include_in_schema=False)
@protect_response(login_failed_exc)
async def oauth2_password_login(
    form_data: OAuth2PasswordRequestFormDep, token_service: TokenServiceDep, user_service: UserServiceDep
) -> OAuth2PasswordResponse:
    user = await auth_user(user_service, username=form_data.username, password=form_data.password)
    return token_service.get_oauth2_response(user)
