from fastapi import HTTPException, Depends
from app.modules.auth.dependencies import get_current_user


def require_admin(user=Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return user
