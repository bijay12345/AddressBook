from app.core.config import settings
from fastapi import FastAPI
from app.core.logging import setup_logging
import logging
from app.core.exceptions import address_not_found_handler
from app.services.address_service import AddressNotFoundError

setup_logging()

app = FastAPI(name=settings.APP_NAME, version="1.0.0")
logger = logging.getLogger(__name__)
app.add_exception_handler(AddressNotFoundError, address_not_found_handler)


@app.get("/health")
def health():
    return {"message": "OK"}