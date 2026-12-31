from fastapi import status

from apps.user.services import UserService
from errors.api_exc import APIExc
from models.user import User


async def auth_user(user_service: UserService, username: str, password: str) -> User:
    user = await user_service.get_by_username(username)

    if not user:
        raise APIExc(status=status.HTTP_404_NOT_FOUND, msg="User not found", fields={"username": "Username not found"})

    if not user_service.verify_password(user, password=password):
        raise APIExc(
            status=status.HTTP_422_UNPROCESSABLE_CONTENT,
            msg="Password is incorrect",
            fields={"password": "Password is incorrect"},
        )

    return user
