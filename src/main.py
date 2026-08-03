import asyncio
import os.path
from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from asgiref.wsgi import WsgiToAsgi
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from guard import SecurityConfig, SecurityMiddleware
from sqladmin import Admin
from starlette.middleware.cors import CORSMiddleware

from core.databace import engine
from core.logger import logger
from src.admin import views
from src.admin.auth import AdminAuth
from src.api.classes import router as class_router

# pyrefly: ignore [missing-import]
from src.api.marks import router as marks_router
from src.api.schools import router as school_router
from src.api.users import router as auth_router

# pyrefly: ignore [missing-import]
from src.cache.app import app as flask_app
from src.config import settings
from src.consts import consts

# pyrefly: ignore [missing-module-attribute]
from src.exceptions import ServerError, ServerInMaintenance
from src.health.health import health_check_db, health_check_redis
from src.init import redis_manager

# pyrefly: ignore [missing-import]
from src.middlewares import analysis

# pyrefly: ignore [missing-import]
from src.tasks import analysis as task_analysis

config = SecurityConfig(
    rate_limit=consts.rate_limit,
    custom_log_file=consts.custom_log_file,
    redis_url=settings.REDIS_URL.link,
    enable_redis=True,
    enable_rate_limiting=True,
    redis_prefix="security",
    exclude_paths=["/admin","/cache","/docs"],
)


@asynccontextmanager
async def lifespan(app: FastAPI):

    await redis_manager.connect()
    await health_check_db()
    await health_check_redis()
    FastAPICache.init(RedisBackend(redis_manager.redis), prefix="fastapi-cache")

    logger.info("Успешный запуск приложения")
    asyncio.create_task(task_analysis.update_analysis_data())

    yield
    await redis_manager.close()


app = FastAPI(lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_methods=["*"], allow_headers=["*"], allow_credentials=True)

@app.get("/ping")
async def pong():
    return "Ok"

app.mount("/cache", WsgiToAsgi(flask_app))
auth = AdminAuth(secret_key=settings.ADMIN_SECRET_KEY)
admin = Admin(app=app, engine=engine, authentication_backend=auth, templates_dir="admin")
admin.add_view(views.AdsModel)
admin.add_view(views.LikesModelView)
admin.add_view(views.NotificationModelView)
admin.add_view(views.ClassesModelView)
admin.add_view(views.SchoolsModelView)
admin.add_view(views.SessionsModelView)
admin.add_view(views.UsersModelView)


@app.middleware("http")
async def check_maintenance_lock(request: Request, call_next):
    response:Response = await call_next(request)
    if os.path.exists(Path(__file__).parent / "maintenance.lock"):
        raise ServerInMaintenance
    return response





@app.middleware("http")
async def check_valid_session(request: Request, call_next):
    session_cookie = request.cookies.get("s_id", None)
    class_id_cookie = request.cookies.get("c_id", None)
    response: Response = await call_next(request)
    if session_cookie is None and class_id_cookie is not None:
        response.delete_cookie("c_id")
    return response

if settings.MODE == "PROD":
    app.add_middleware(SecurityMiddleware, config=config)

app.add_middleware(analysis.AnalysisMiddleware)
app.include_router(auth_router)
app.include_router(class_router)
app.include_router(school_router)
app.include_router(marks_router)

@app.exception_handler(ServerError)
async def unicorn_exception_handler(request: Request, exc: ServerError):
    return JSONResponse(status_code=exc.status_code, content={"message": exc.detail})


if __name__ == "__main__":

    uvicorn.run(app, host="0.0.0.0")
