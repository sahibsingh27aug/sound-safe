import jwt
from passlib.context import CryptContext
from sqlmodel import Session, select

from app.api.schemas import UserCreate
from app.config import settings
from app.database.models import User

password_context = CryptContext(schemes=["argon2"], deprecated="auto")


class UserService:
    def __init__(self, session: Session):
        self.session = session

    def add_user(self, user: UserCreate) -> User:
        db_user = User(
            email=user.email,
            password_hash=password_context.hash(user.password),
        )
        self.session.add(db_user)
        self.session.commit()
        self.session.refresh(db_user)

        return db_user

    def generate_token(self, email: str, password: str) -> str | None:
        user = self.session.scalar(select(User).where(User.email == email))

        if user is None:
            return None

        if not password_context.verify(password, user.password_hash):
            return None

        payload = {"sub": str(user.id)}
        return jwt.encode(
            payload,
            settings.JWT_SECRET,
            algorithm=settings.JWT_ALGORITHM,
        )