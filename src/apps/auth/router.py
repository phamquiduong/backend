from fastapi import APIRouter

from apps.auth.depends.auth_service import AuthServiceDep
from apps.auth.schemas.auth import AuthResponse, OAuth2PasswordRequestFormDep, OAuth2PasswordResponse
from apps.auth.schemas.login_with_password import LoginWithPassword
from apps.user.depends import UserServiceDep

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
async def login_with_password(
    request: LoginWithPassword, user_service: UserServiceDep, auth_service: AuthServiceDep
) -> AuthResponse:
    user = await user_service.auth_with_password(username=request.username, password=request.password)
    return auth_service.create_auth_response(user)


@router.post("/token", include_in_schema=False)
async def oauth2_password_login(
    form_data: OAuth2PasswordRequestFormDep, user_service: UserServiceDep, auth_service: AuthServiceDep
) -> OAuth2PasswordResponse:
    user = await user_service.auth_with_password(username=form_data.username, password=form_data.password)
    return auth_service.get_oauth2_response(user)
