from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import relationship
from app.config.database import Base
from .base import TimestampMixin


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id_user = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey("roles.id_role"), nullable=False)
    fullname = Column(String(150), nullable=False)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(150), unique=True, nullable=False, index=True)

    phone_country_code = Column(String(10), nullable=True)
    phone_number = Column(String(20), unique=True, nullable=True)

    password = Column(String(255), nullable=False)

    email_verified_at = Column(DateTime, nullable=True)
    phone_verified_at = Column(DateTime, nullable=True)

    last_login_at = Column(DateTime, nullable=True)

    is_active = Column(Boolean, default=True)

    role = relationship("Role", back_populates="users")
    password_reset_tokens = relationship("PasswordResetToken", back_populates="user")
    activity_logs = relationship("UserActivityLog", back_populates="user")