from fastapi import APIRouter, Depends
from app.common.dependencies import require_admin

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/stats")
async def admin_stats(user=Depends(require_admin)):
    return {"message": "admin data"}
