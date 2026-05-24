from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.modules.auth.schema import UserCreate, UserLogin, Token, UserOut
from app.modules.auth.service import AuthService
from app.modules.auth.dependencies import get_current_user

from app.common.response import success_response
from app.modules.auth.schema import UserOut

router = APIRouter(prefix="/auth", tags=["Auth"])

service = AuthService()


@router.post("/register")
async def register(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    user = await service.register(db, payload.email, payload.password)

    return success_response(
        data={"id": user.id, "email": user.email}, message="User created successfully"
    )


@router.post("/login")
async def login(payload: UserLogin, db: AsyncSession = Depends(get_db)):
    token = await service.login(db, payload.email, payload.password)

    return success_response(
        data={"access_token": token, "token_type": "bearer"}, message="Login successful"
    )


@router.get("/me")
async def me(user=Depends(get_current_user)):
    return success_response(data={"id": user["id"], "email": user["email"]})
