import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from errors.api_exc import APIException
from schemas.error import ErrorResponse

logger = logging.getLogger(__name__)


def handle_error(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
        return ErrorResponse.from_request_validation_error(exc).to_json_response()

    @app.exception_handler(APIException)
    async def api_exception_handler(request: Request, exc: APIException) -> JSONResponse:
        return ErrorResponse.from_api_exception(exc).to_json_response()

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
        return ErrorResponse.from_http_exception(exc).to_json_response()

    @app.exception_handler(Exception)
    async def exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.exception("Server error: %s", exc)
        return ErrorResponse.from_exception(exc).to_json_response()
