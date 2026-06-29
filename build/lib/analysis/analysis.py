import datetime
import json
from datetime import timedelta

import aiofiles
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response
from uuid_utils import uuid7


class AnalysisMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        self.app = app

    async def dispatch_func(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        response: Response = await call_next(request)
        datetime.datetime.now(tz=datetime.UTC)
        analysis_cookie = request.cookies.get("_a_uuid")
        anal_date = request.cookies.get("_a_d")

        if analysis_cookie is None:
            id = str(uuid7())
            language = request.headers.get("Accept-Language").split(",")[0]
            open_site_date = datetime.datetime.now()
            response.set_cookie(
                key="_a_uuid",
                value=id,
                expires=datetime.datetime.now(datetime.UTC) + timedelta(hours=24),
            )
            response.set_cookie(key="language", value=language)
            async with aiofiles.open("analysis.jsonl", "a") as fl:
                await fl.write(
                    json.dumps(
                        {
                            "a_uuid": id,
                            "language": language,
                            "open_site_date": open_site_date.timestamp(),
                        },
                    )
                    + "\n",
                )
        if anal_date is None:
            response.set_cookie(key="_a_d", value=int(open_site_date.timestamp()))
        return response
