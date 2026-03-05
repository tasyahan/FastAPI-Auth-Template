from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base
from .base import TimestampMixin


class UserActivityLog(Base, TimestampMixin):
    __tablename__ = "user_activity_logs"

    id_user_activity_log = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id_user"), nullable=False)

    status_code = Column(String(45), nullable=True)
    action = Column(String(100), nullable=False)

    user = relationship("User", back_populates="activity_logs")