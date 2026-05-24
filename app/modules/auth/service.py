from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
import os

from app.modules.auth.model import User
from app.modules.auth.repository import UserRepository

from app.common.exceptions import UserAlreadyExists, InvalidCredentials

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

SECRET_KEY = os.getenv("JWT_SECRET", "secret")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))


class AuthService:
    def __init__(self):
        self.repo = UserRepository()

    def hash_password(self, password: str):
        return pwd_context.hash(password)

    def verify_password(self, plain, hashed):
        return pwd_context.verify(plain, hashed)

    def create_token(self, data: dict):
        payload = data.copy()
        expire = datetime.utcnow() + timedelta(minutes=EXPIRE_MINUTES)
        payload.update({"exp": expire})
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    async def register(self, db, email: str, password: str):
        existing = await self.repo.get_by_email(db, email)
        if existing:
            raise UserAlreadyExists("User already exists")

        user = User(email=email, hashed_password=self.hash_password(password))

        return await self.repo.create(db, user)

    async def login(self, db, email: str, password: str):
        user = await self.repo.get_by_email(db, email)

        if not user or not self.verify_password(password, user.hashed_password):
            raise InvalidCredentials("Invalid email or password")

        token = self.create_token({"sub": str(user.id), "role": user.role})
        return token
