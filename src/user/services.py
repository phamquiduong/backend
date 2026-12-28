from uuid import UUID

from fastapi import HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession

from common.models import User
from common.services import PasswordService
from user.schemas import UserCreateWithPassword


class UserService:
    def __init__(self, session: AsyncSession, password_service: PasswordService):
        self.session = session
        self.password_service = password_service

    async def create_with_password(self, user_create_with_password: UserCreateWithPassword) -> User:
        password_hashed = self.password_service.hash(user_create_with_password.password)
        user = User(username=user_create_with_password.username, password=password_hashed)

        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)

        return user

    async def get_by_id(self, user_id: UUID) -> User:
        user = await self.session.get(User, user_id)
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user
