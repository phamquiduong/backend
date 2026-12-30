from fastapi import APIRouter

from apps.auth.depends import AuthServiceDep
from apps.auth.schemas.auth import AuthResponse
from apps.auth.schemas.login_with_password import LoginWithPassword
from apps.user.depends import UserServiceDep

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
async def login_with_password(
    request: LoginWithPassword, user_service: UserServiceDep, auth_service: AuthServiceDep
) -> AuthResponse:
    user = await user_service.auth_with_password(username=request.username, password=request.password)
    return auth_service.get_auth_response(user)
