from contextvars import ContextVar
from uuid import uuid4

_request_id_ctx: ContextVar[str] = ContextVar("request_id", default="-")


def _get_request_id() -> str:
    return _request_id_ctx.get()


class RequestIdFilter:
    def filter(self, record):
        record.request_id = _get_request_id()
        return True


class RequestIdMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))
        request_id = headers.get(b"x-request-id", b"").decode("ascii", errors="ignore")
        request_id = request_id or str(uuid4())

        token = _request_id_ctx.set(request_id)
        scope.setdefault("state", {})["request_id"] = request_id

        async def send_with_request_id(message):
            if message["type"] == "http.response.start":
                message["headers"] = [
                    (key, value) for key, value in message.get("headers", []) if key.lower() != b"x-request-id"
                ]
                message["headers"].append((b"x-request-id", request_id.encode("ascii")))

            await send(message)

        try:
            await self.app(scope, receive, send_with_request_id)
        finally:
            _request_id_ctx.reset(token)
