from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from app.config.database import Base
from .base import TimestampMixin


class Role(Base, TimestampMixin):
    __tablename__ = "roles"

    id_role = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    type = Column(String(50), unique=True, nullable=False)
    users = relationship("User", back_populates="role")