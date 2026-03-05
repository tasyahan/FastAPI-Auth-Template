from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import SessionLocal
from app.schemas.auth import RegisterSchema, LoginSchema
from app.services.auth import register_user, login_user, get_user_detail
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Auth"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):
    result = register_user(db, data)
    return result


@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    result = login_user(db, data)
    return result


@router.get("/user")
def get_user(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return get_user_detail(db, current_user)