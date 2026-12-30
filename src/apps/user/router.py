from uuid import UUID

from fastapi import APIRouter, status
from sqlalchemy.exc import IntegrityError

from apps.auth.depends.auth_user import AuthUserDep
from apps.user.depends import UserServiceDep
from apps.user.error import ErrorCode, UserExc
from apps.user.schemas.create import UserRegisterWithPassword
from apps.user.schemas.list import GetListUserDep, ListUserResponse
from apps.user.schemas.public import UserPublic
from decorators.protect_response import protect_response

router = APIRouter(prefix="/users", tags=["User"])


@router.post("", status_code=status.HTTP_201_CREATED)
@protect_response(UserExc(status=status.HTTP_400_BAD_REQUEST, code=ErrorCode.REGISTER_FAILED, msg="Register failed"))
async def register_user_with_password(request: UserRegisterWithPassword, user_service: UserServiceDep) -> UserPublic:
    try:
        user = await user_service.create_with_password(username=request.username, password=request.password)
    except IntegrityError as exc:
        # Handle username unique constraint
        if exc.orig.diag.constraint_name == "users_username_key":  # type:ignore
            raise UserExc(
                status=status.HTTP_409_CONFLICT,
                code=ErrorCode.REGISTER_CONFLICT_USERNAME,
                msg="User already exist",
                fields={"username": "Username already exist"},
            )

    return UserPublic.from_model(user)


@router.get("")
async def get_list_users(request: GetListUserDep, user_service: UserServiceDep) -> ListUserResponse:
    users = await user_service.get_list(request)
    total = await user_service.count()

    return ListUserResponse(
        data=[UserPublic.from_model(user) for user in users],
        page_size=request.page_size,
        page_number=request.page_number,
        total_items=total,
    )


@router.get("/me")
async def get_auth_user(auth_user: AuthUserDep) -> UserPublic:
    return UserPublic.model_validate(auth_user.model_dump())


@router.get("/{user_id}")
async def get_user_by_id(user_id: UUID, user_service: UserServiceDep) -> UserPublic:
    user = await user_service.get_by_id(user_id)

    if user is None:
        raise UserExc(
            status=status.HTTP_404_NOT_FOUND,
            code=ErrorCode.USER_ID_NOT_FOUND,
            msg="User not found",
            fields={"user_id": "User ID not found"},
        )

    return UserPublic.from_model(user)
