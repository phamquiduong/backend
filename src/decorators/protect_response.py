import logging
from functools import wraps

from errors.api_exc import APIExc

logger = logging.getLogger(__name__)


def protect_response(exc: APIExc):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except APIExc:
                raise exc

        return wrapper

    return decorator
