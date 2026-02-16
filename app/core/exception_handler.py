from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from app.core.response import make_response


def register_exception_handlers(app):
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        body, status = make_response(
            code=exc.status_code,
            message=str(exc.detail),
            status=exc.status_code,
            flag=False,
        )
        return JSONResponse(content=body, status_code=status)

    @app.exception_handler(IntegrityError)
    async def db_integrity_handler(request: Request, exc: IntegrityError):
        body, status = make_response(
            code=409,
            message="Database integrity violation",
            status=409,
            flag=False,
        )
        return JSONResponse(content=body, status_code=status)

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        body, status = make_response(
            code=500,
            message="Internal server error",
            status=500,
            flag=False,
        )
        return JSONResponse(content=body, status_code=status)
