from apps.auth.consts.token_type import TokenType
from apps.auth.schemas.access_token import AccessTokenPayload
from apps.auth.schemas.auth import AuthResponse, OAuth2PasswordResponse
from apps.auth.schemas.refresh_token import RefreshTokenPayload
from models.user import User
from services.token import TokenService


class AuthService:
    def __init__(self, token_service: TokenService) -> None:
        self.token_service = token_service

    def create_access_payload(self, user: User) -> AccessTokenPayload:
        return AccessTokenPayload.from_user(user)

    def create_refresh_payload(self, user: User) -> RefreshTokenPayload:
        return RefreshTokenPayload.from_user(user)

    def create_access_token(self, payload: AccessTokenPayload) -> str:
        return self.token_service.generate(payload.model_dump())

    def create_refresh_token(self, payload: RefreshTokenPayload) -> str:
        return self.token_service.generate(payload.model_dump())

    def create_auth_response(self, user: User) -> AuthResponse:
        access_payload = self.create_access_payload(user)
        refresh_payload = self.create_refresh_payload(user)

        return AuthResponse(
            access_token=self.create_access_token(access_payload),
            access_exp=access_payload.exp,
            refresh_token=self.create_refresh_token(refresh_payload),
            refresh_exp=refresh_payload.exp,
        )

    def get_oauth2_response(self, user: User) -> OAuth2PasswordResponse:
        access_payload = self.create_access_payload(user)
        return OAuth2PasswordResponse(access_token=self.create_access_token(access_payload))

    def decode_access_payload(self, token: str) -> AccessTokenPayload:
        payload = self.token_service.decode(token)
        access_payload = AccessTokenPayload.model_validate(payload)

        if access_payload.type != TokenType.ACCESS:
            raise ValueError("Required access token")

        return access_payload
