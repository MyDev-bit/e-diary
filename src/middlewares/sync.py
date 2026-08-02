from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response


class SyncMiddleware(BaseHTTPMiddleware):
    def __init__(self,app) -> None:
        self.app = app

    # pyrefly: ignore [bad-override-mutable-attribute]
    async def dispatch_func(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        response = await call_next(request)

        return response
