from apps.auth.schemas.access_token import AccessTokenPayload
from apps.auth.schemas.auth import AuthResponse
from apps.auth.schemas.refresh_token import RefreshTokenPayload
from models.user import User
from services.token import TokenService


class AuthService:
    def __init__(self, token_service: TokenService) -> None:
        self.token_service = token_service

    def get_access_payload(self, user: User) -> AccessTokenPayload:
        return AccessTokenPayload.from_user(user)

    def get_refresh_payload(self, user: User) -> RefreshTokenPayload:
        return RefreshTokenPayload.from_user(user)

    def create_access_token(self, payload: AccessTokenPayload) -> str:
        return self.token_service.generate(payload.model_dump())

    def create_refresh_token(self, payload: RefreshTokenPayload) -> str:
        return self.token_service.generate(payload.model_dump())

    def get_auth_response(self, user: User) -> AuthResponse:
        access_payload = self.get_access_payload(user)
        refresh_payload = self.get_refresh_payload(user)

        return AuthResponse(
            access_token=self.create_access_token(access_payload),
            access_exp=access_payload.exp,
            refresh_token=self.create_refresh_token(refresh_payload),
            refresh_exp=refresh_payload.exp,
        )
