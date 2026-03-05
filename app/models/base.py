from sqlalchemy import Column, DateTime
from sqlalchemy.sql import func
from app.config.database import Base


class TimestampMixin:
    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )