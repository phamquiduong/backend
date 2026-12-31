import uuid
from uuid import UUID

from sqlmodel import func, select
from sqlmodel.ext.asyncio.session import AsyncSession

from apps.user.schemas.list import _GetListUser
from models.user import User
from services.password import PasswordService


class UserService:
    def __init__(self, session: AsyncSession, password_service: PasswordService):
        self.session = session
        self.password_service = password_service

    async def create_with_password(self, username: str, password: str) -> User:
        # Hash the password before save
        password_hashed = self.password_service.hash(password)

        user = User(username=username, password=password_hashed)

        self.session.add(user)
        await self.session.commit()

        return user

    async def get_by_id(self, user_id: UUID) -> User | None:
        return await self.session.get(User, user_id)

    async def get_by_username(self, username: str) -> User | None:
        result = await self.session.exec(select(User).where(User.username == username))
        return result.first()

    async def get_list(self, get_list: _GetListUser) -> list[User]:
        stmt = get_list.apply_stmt(User)
        result = await self.session.exec(stmt)
        return list(result)

    async def count(self) -> int:
        result = await self.session.exec(select(func.count()).select_from(User))
        return result.one()

    def verify_password(self, user: User, password: str) -> bool:
        return (user.password is not None) and self.password_service.verify(password, user.password)

    async def change_password(self, user: User, new_password: str) -> User:
        # Hash the password before save
        user.password = self.password_service.hash(new_password)

        # Update version to revoked all tokens
        user.version = uuid.uuid4()

        self.session.add(user)
        await self.session.commit()

        return user
