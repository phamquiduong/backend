from collections.abc import Mapping

from fastapi import HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from errors.api_exc import APIExc

exclude_keys: set[str] = {"body", "query", "path", "header", "cookie"}


class _FieldError(BaseModel):
    name: str
    message: str


class ErrorResponse(BaseModel):
    status: int
    message: str
    headers: Mapping[str, str] | None = None
    fields: list[_FieldError] | None = None

    @classmethod
    def from_request_validation_error(cls, exc: RequestValidationError):
        fields = [
            _FieldError(
                name=error["loc"][0] if error["loc"][0] not in exclude_keys else "__all__", message=error["msg"]
            )
            for error in exc.errors()
        ]
        return ErrorResponse(status=status.HTTP_422_UNPROCESSABLE_CONTENT, message="Invalid", fields=fields)

    @classmethod
    def from_api_exception(cls, exc: APIExc):
        fields = [_FieldError(name=name, message=msg) for name, msg in exc.fields.items()] if exc.fields else None
        return ErrorResponse(status=exc.status_code, message=exc.detail, fields=fields, headers=exc.headers)

    @classmethod
    def from_http_exception(cls, exc: HTTPException):
        return ErrorResponse(status=exc.status_code, message=exc.detail, headers=exc.headers)

    @classmethod
    def from_exception(cls, exc: Exception):
        return ErrorResponse(status=status.HTTP_500_INTERNAL_SERVER_ERROR, message="Internal Server Error")

    def to_json_response(self):
        return JSONResponse(self.model_dump(exclude_none=True), status_code=self.status, headers=self.headers)
