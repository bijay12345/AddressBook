from fastapi import Request
from fastapi.responses import JSONResponse
from app.services.address_service import AddressNotFoundError


async def address_not_found_handler(request: Request, exc: AddressNotFoundError):
    return JSONResponse(
        status_code = 404,
        content={
            "message": str(exc)
        }
    )