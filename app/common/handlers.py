from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from app.common.exceptions import AppException
from fastapi.exceptions import RequestValidationError


from app.common.exceptions import (
    UserAlreadyExists,
    InvalidCredentials,
)


def app_exception_handler(_request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "data": None, "message": exc.message},
    )


def generic_exception_handler(_request: Request, _exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"success": False, "data": None, "message": "Internal server error"},
    )


def user_already_exists_handler(_request: Request, exc: UserAlreadyExists):
    return JSONResponse(
        status_code=400,
        content={"success": False, "message": exc.message},
    )


def invalid_credentials_handler(_request: Request, exc: InvalidCredentials):
    return JSONResponse(
        status_code=401,
        content={"success": False, "message": exc.message},
    )


def validation_exception_handler(_request: Request, exc: RequestValidationError):
    errors = exc.errors()

    first_error = errors[0]
    loc = first_error["loc"]
    msg = first_error["msg"]

    # extract field name only (remove "body", "query", etc.)
    field = ".".join(str(x) for x in loc if x not in ("body", "query", "path"))

    # friendly message mapping
    if msg == "Field required":
        message = f"{field} is required"
    else:
        message = f"{field}: {msg}"

    return JSONResponse(
        status_code=422,
        content={"success": False, "message": message},
    )


def http_exception_handler(_: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "data": None,
            "message": exc.detail,
        },
    )
