"""Health check endpoint.

Useful for:
- Load balancer health probes
- Quick API liveness verification during interview
- Confirming DB connectivity (extend as needed)
"""
from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health_check():
    return {"status": "ok", "message": "API is running"}
