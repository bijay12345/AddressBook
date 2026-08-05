from app.core.config import settings
from fastapi import FastAPI
from app.core.logging import setup_logging
import logging
from app.core.exception import address_not_found_handler
from app.services.address_service import AddressNotFoundError
from app.api.address import router as address_router
from app.core.database import engine, Base

setup_logging()
app = FastAPI(title=settings.APP_NAME, version="1.0.0")

logger = logging.getLogger(__name__)

# Handlers
app.add_exception_handler(AddressNotFoundError, address_not_found_handler)

# Routers
app.include_router(address_router)
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    logger.info("HEALTH CHECK")
    return {"message": "OK"}