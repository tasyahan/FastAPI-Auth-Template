from sqlalchemy.orm import Session
from app.models.user_activity_log import UserActivityLog


def create_activity_log(db: Session, user_id: int, action: str, status_code: str):
    log = UserActivityLog(
        user_id=user_id,
        action=action,
        status_code=status_code
    )

    db.add(log)
    db.commit()