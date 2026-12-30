from enum import StrEnum

from errors.api_exc import APIException


class UserExc(APIException):
    app = "USER"


class ErrorCode(StrEnum):
    REGISTER_CONFLICT_USERNAME = "REGISTER_CONFLICT_USERNAME"
    USER_ID_NOT_FOUND = "USER_ID_NOT_FOUND"

    REGISTER_FAILED = "REGISTER_FAILED"
