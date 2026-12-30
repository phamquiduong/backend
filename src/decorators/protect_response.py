import logging
from functools import wraps

from errors.api_exc import APIException

logger = logging.getLogger(__name__)


def protect_response(exc: APIException):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except APIException:
                raise exc

        return wrapper

    return decorator
