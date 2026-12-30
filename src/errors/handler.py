import logging

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from errors.api_exc import APIExc
from schemas.error import ErrorResponse, FieldError

_logger = logging.getLogger(__name__)


def handle_error(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
        fields = [
            FieldError(name=error["loc"][-1] if isinstance(error["loc"][-1], str) else "__all__", message=error["msg"])
            for error in exc.errors()
        ]
        err_res = ErrorResponse(
            status=status.HTTP_400_BAD_REQUEST, code="SYS_INVALID", message="Invalid", fields=fields
        )
        return JSONResponse(err_res.model_dump(exclude_none=True), status_code=err_res.status)

    @app.exception_handler(APIExc)
    async def api_exception_handler(request: Request, exc: APIExc) -> JSONResponse:
        err_res = ErrorResponse(status=exc.status_code, code=exc.code, message=exc.detail, fields=exc.fields)
        return JSONResponse(err_res.model_dump(exclude_none=True), status_code=err_res.status, headers=exc.headers)

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
        err_res = ErrorResponse(status=exc.status_code, code="SYS_INVALID", message=exc.detail)
        return JSONResponse(err_res.model_dump(exclude_none=True), status_code=err_res.status, headers=exc.headers)

    @app.exception_handler(Exception)
    async def exception_handler(request: Request, exc: Exception) -> JSONResponse:
        _logger.exception("Server error: %s", exc)
        err_res = ErrorResponse(
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            code="SYS_INTERNAL_SERVER_ERROR",
            message="Internal Server Error",
        )
        return JSONResponse(err_res.model_dump(exclude_none=True), status_code=err_res.status)
