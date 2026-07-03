"""API v1 router.

Import and include all v1 route modules here.
"""
from fastapi import APIRouter

from app.api.v1.health import router as health_router

router = APIRouter()

# Health check endpoint (always included)
router.include_router(health_router)

# Future endpoints:
# router.include_router(users_router, prefix="/users", tags=["Users"])
# router.include_router(items_router, prefix="/items", tags=["Items"])
