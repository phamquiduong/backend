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
