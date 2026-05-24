from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.common.exceptions import AppException
from app.common.handlers import app_exception_handler, generic_exception_handler
from fastapi.exceptions import RequestValidationError
from app.common.handlers import validation_exception_handler
from starlette.exceptions import HTTPException as StarletteHTTPException


from app.modules.auth.router import router as auth_router
from app.modules.notes.router import router as notes_router
from app.modules.admin.router import router as admin_router


from app.db.session import engine
from app.db.base import Base

from app.common.exceptions import (
    UserAlreadyExists,
    InvalidCredentials,
)

from app.common.handlers import (
    user_already_exists_handler,
    invalid_credentials_handler,
    http_exception_handler,
)


# -----------------------------
# APP INITIALIZATION
# -----------------------------
app = FastAPI(
    title="Production FastAPI MVP",
    version="1.0.0",
    description="Auth + Notes backend (clean architecture)",
)

# -----------------------------
# EXCEPTION HANDLERS REGISTRATION
# -----------------------------
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(UserAlreadyExists, user_already_exists_handler)
app.add_exception_handler(InvalidCredentials, invalid_credentials_handler)

# -----------------------------
# CORS CONFIG (PRODUCTION SAFE DEFAULT)
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# ROUTES REGISTRATION
# -----------------------------
app.include_router(auth_router)
app.include_router(notes_router)
app.include_router(admin_router)


# -----------------------------
# HEALTH CHECK ENDPOINT
# -----------------------------
@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "fastapi-mvp"}


# -----------------------------
# STARTUP EVENT (DB INIT HOOK)
# -----------------------------
@app.on_event("startup")
async def on_startup():
    """
    Creates DB tables on startup (DEV ONLY).
    In production → use Alembic migrations.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
