from typing import Annotated, Literal

from fastapi import Depends

from apps.user.schemas.public import UserPublic
from schemas.get_list import GetListRequest, GetListResponse


class _GetListUser(GetListRequest):
    _SortField = Literal[
        "username",
        "username__desc",
        "email",
        "email__desc",
        "phone_number",
        "phone_number__desc",
    ]
    sort: _SortField | None = None

    # Filter
    is_email_verified: bool | None = None
    is_phone_verified: bool | None = None
    is_active: bool | None = None


GetListUserDep = Annotated[_GetListUser, Depends()]


class ListUserResponse(GetListResponse[UserPublic]):
    pass
