import datetime
import json
import pathlib
import sys
from datetime import timedelta

import aiofiles
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

if sys.version_info < (3,14):
    from uuid_utils import uuid7
else:
    from uuid import uuid7

path = pathlib.Path(__file__).parent.parent.parent.parent / "storage"

class AnalysisMiddleware(BaseHTTPMiddleware):
    def __init__(self, app) -> None:
        self.app = app

    # pyrefly: ignore [bad-override-mutable-attribute]
    async def dispatch_func(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        response: Response = await call_next(request)
        datetime.datetime.now(tz=datetime.UTC)
        analysis_cookie = request.cookies.get("_a_uuid")
        anal_date = request.cookies.get("_a_d")
        open_site_date = datetime.datetime.now()
        if analysis_cookie is None:
            id = str(uuid7())
            # pyrefly: ignore [missing-attribute]
            language = request.headers.get("Accept-Language").split(",")[0]

            response.set_cookie(
                key="_a_uuid",
                value=id,
                expires=datetime.datetime.now(datetime.UTC) + timedelta(hours=24),
            )
            response.set_cookie(key="language", value=language)
            async with aiofiles.open(path / "analysis.jsonl", "a") as fl:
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
            open_site_date = datetime.datetime.now()
            # pyrefly: ignore [bad-argument-type]
            response.set_cookie(key="_a_d", value=int(open_site_date.timestamp()))
        return response
