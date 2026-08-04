from app.core.config import settings
from fastapi import FastAPI
from app.core.logging import setup_logging
import logging

setup_logging()

app = FastAPI(name=settings.APP_NAME, version="1.0.0")
logger = logging.getLogger(__name__)

logger.info("STARTED APP")

@app.get("/health")
def health():
    return {"message": "OK"}