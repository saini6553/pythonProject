from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.utils.auth import admin_required

from app.database.dependencies import get_db
from app.crud.user_crud import (
    get_all_users,
    get_user_by_id,
    update_user,
    delete_user
)
from app.schemas.user_schema import UserUpdate

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/")
def get_users(
    admin=Depends(admin_required),
    db: Session = Depends(get_db)
):
    return get_all_users(db)


@router.get("/{user_id}")
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = get_user_by_id(
        db,
        user_id
    )

    if not user:
        return {
            "message": "User not found"
        }

    return user


@router.put("/{user_id}")
def update_user_api(
    user_id: int,
    user: UserUpdate,
    db: Session = Depends(get_db)
):

    updated_user = update_user(
        db,
        user_id,
        user.username,
        user.email
    )

    if not updated_user:
        return {
            "message": "User not found"
        }

    return updated_user


@router.delete("/{user_id}")
def delete_user_api(
    user_id: int,
    admin=Depends(admin_required),
    db: Session = Depends(get_db)
):

    deleted = delete_user(
        db,
        user_id
    )

    if not deleted:
        return {
            "message": "User not found"
        }

    return {
        "message": "User deleted successfully"
    }


