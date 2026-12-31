import logging

from fastapi import APIRouter

router = APIRouter()

_logger = logging.getLogger(__name__)


@router.get("/", include_in_schema=False)
async def health_check():
    _logger.info("Health check")
    return {"status": "ok"}
