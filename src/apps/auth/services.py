import secrets
import uuid
from datetime import datetime, timedelta

from redis.asyncio import Redis

from apps.auth.schemas.access_token import AccessTokenPayload
from apps.auth.schemas.auth import AuthResponse, OAuth2PasswordResponse
from apps.auth.schemas.refresh_token import RefreshTokenPayload
from models.user import User
from services.jwt_token import JWTService


class TokenService:
    def __init__(self, jwt_service: JWTService, redis: Redis) -> None:
        self.token_service = jwt_service
        self.redis = redis

    # Access token
    def _create_access_payload(self, user: User) -> AccessTokenPayload:
        return AccessTokenPayload.from_user(user)

    def _create_access_token(self, payload: AccessTokenPayload) -> str:
        return self.token_service.generate(payload.model_dump())

    def decode_access_payload(self, token: str) -> AccessTokenPayload:
        payload = self.token_service.decode(token)
        return AccessTokenPayload.model_validate(payload)

    # Refresh token
    def _create_refresh_payload(self, user: User) -> RefreshTokenPayload:
        return RefreshTokenPayload.from_user(user)

    def _create_refresh_token(self, payload: RefreshTokenPayload) -> str:
        return self.token_service.generate(payload.model_dump())

    def decode_refresh_token(self, token: str) -> RefreshTokenPayload:
        payload = self.token_service.decode(token)
        return RefreshTokenPayload.model_validate(payload)

    # Token response
    def create_auth_response(self, user: User) -> AuthResponse:
        access_payload = self._create_access_payload(user)
        refresh_payload = self._create_refresh_payload(user)

        return AuthResponse(
            access_token=self._create_access_token(access_payload),
            access_exp=access_payload.exp,
            refresh_token=self._create_refresh_token(refresh_payload),
            refresh_exp=refresh_payload.exp,
        )

    def get_oauth2_response(self, user: User) -> OAuth2PasswordResponse:
        access_payload = self._create_access_payload(user)
        return OAuth2PasswordResponse(access_token=self._create_access_token(access_payload))

    # Revoke
    @staticmethod
    def _revoke_key(jti: uuid.UUID) -> str:
        return f"blacklist:{jti}"

    async def revoke(self, jti: uuid.UUID, exp: datetime) -> None:
        await self.redis.set(self._revoke_key(jti), b"1", exat=exp)

    async def is_revoked(self, jti: uuid.UUID) -> bool:
        value = await self.redis.get(self._revoke_key(jti))
        return value is not None

    # Onetime login token
    @staticmethod
    def _onetime_key(token_hash: str) -> str:
        return f"login_token:{token_hash}"

    async def set_onetime(self, user: User) -> str:
        token_hash = secrets.token_urlsafe(32)
        await self.redis.set(self._onetime_key(token_hash), user.id.bytes, ex=timedelta(minutes=5))
        return token_hash

    async def get_onetime(self, token_hash: str) -> uuid.UUID | None:
        value = await self.redis.get(self._onetime_key(token_hash))

        if isinstance(value, bytes):
            await self.redis.delete(self._onetime_key(token_hash))
            return uuid.UUID(bytes=value)
