from sqlalchemy.orm import Session
from app.models.user_model import User


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, user):
    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_all_users(db: Session):
    return db.query(User).all()


def get_user_by_id(
    db: Session,
    user_id: int
):
    return db.query(User).filter(
        User.id == user_id
    ).first()


def update_user(
    db: Session,
    user_id: int,
    username: str,
    email: str
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return None

    user.username = username
    user.email = email

    db.commit()
    db.refresh(user)

    return user


def delete_user(
    db: Session,
    user_id: int
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return None

    db.delete(user)
    db.commit()

    return True
