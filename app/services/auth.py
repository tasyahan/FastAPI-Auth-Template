from datetime import datetime
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.user_activity_log import UserActivityLog
from app.schemas.auth import RegisterSchema, LoginSchema
from app.utils.security import hash_password, verify_password, create_access_token
from app.services.activity_log import create_activity_log

def register_user(db: Session, data: RegisterSchema):

    existing = db.query(User).filter(
        (User.username == data.username) | (User.email == data.email)
    ).first()

    if existing:
        create_activity_log(
            db,
            existing.id_user if existing else None,
            "Register failed username or email already exists",
            "400"
        )

        return {
            "status": "failed",
            "message": "Username or email already exists"
        }

    user_count = db.query(User).count()
    role_id = 1 if user_count == 0 else 4

    hashed_password = hash_password(data.password)

    user = User(
        fullname=data.fullname,
        username=data.username,
        email=data.email,
        password=hashed_password,
        role_id=role_id
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    create_activity_log(
        db,
        user.id_user,
        "User registered successfully",
        "201"
    )

    return {
        "status": "success",
        "message": "User registered successfully"
    }

def login_user(db: Session, data: LoginSchema):

    user = db.query(User).filter(User.username == data.username).first()

    if not user:
        create_activity_log(db, None, "Login failed username not found", "401")

        return {
            "status": "failed",
            "message": "Invalid credentials"
        }

    if not verify_password(data.password, user.password):
        create_activity_log(db, user.id_user, "Login failed wrong password", "401")

        return {
            "status": "failed",
            "message": "Invalid credentials"
        }

    token = create_access_token({"user_id": user.id_user})

    create_activity_log(db, user.id_user, "Login success", "200")

    return {
        "status": "success",
        "message": "Login success",
        "access_token": token
    }

def get_user_detail(db: Session, current_user: User):

    create_activity_log(
        db,
        current_user.id_user,
        "Get user profile",
        "200"
    )

    return {
        "status": "success",
        "message": "User retrieved successfully",
        "data": {
            "id_user": current_user.id_user,
            "username": current_user.username,
            "fullname": current_user.fullname,
            "email": current_user.email,
        }
    }