from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import func, select
from sqlmodel.ext.asyncio.session import AsyncSession

from apps.user.schemas.create import UserCreateWithPassword
from apps.user.schemas.list import GetListUser
from models.user import User
from services.password import PasswordService


class UserService:
    def __init__(self, session: AsyncSession, password_service: PasswordService):
        self.session = session
        self.password_service = password_service

    async def create_with_password(self, user_create_with_password: UserCreateWithPassword) -> User:
        # Hash the password before save
        password_hashed = self.password_service.hash(user_create_with_password.password)

        try:
            user = User(username=user_create_with_password.username, password=password_hashed)
            self.session.add(user)
            await self.session.commit()
            await self.session.refresh(user)
        except IntegrityError as exc:
            # Handle username unique constraint
            if exc.orig.diag.constraint_name == "users_username_key":  # type:ignore
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")

        return user

    async def get_by_id(self, user_id: UUID) -> User:
        user = await self.session.get(User, user_id)
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user

    async def get_by_username(self, username: str) -> User:
        result = await self.session.exec(select(User).where(User.username == username))
        user = result.first()
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user

    async def get_list(self, get_list: GetListUser) -> list[User]:
        stmt = get_list.apply_stmt(User)
        result = await self.session.exec(stmt)
        return list(result.all())

    async def count(self) -> int:
        result = await self.session.exec(select(func.count()).select_from(User))
        return result.one()

    async def auth_with_password(self, username: str, password: str) -> User:
        user = await self.get_by_username(username)

        if not user.password or not self.password_service.verify(password, user.password):
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Password is incorrect")

        return user
