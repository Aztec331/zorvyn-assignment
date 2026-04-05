"""
User Service

Responsibilities:
- Handle all business logic for users
- Manage user creation, updates, and status
- Enforce uniqueness and role correctness

This layer should NOT contain HTTP routing logic.
"""

from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.user_model import User
from app.schemas.user_schema import UserCreate, UserUpdate


# -------------------------------
# Create User
# -------------------------------
def create_user(db: Session, user_data: UserCreate):
    try:
        # Check if username already exists
        existing_user = db.query(User).filter(User.username == user_data.username).first()

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Username already exists"
            )

        new_user = User(
            username=user_data.username,
            role=user_data.role,
            is_active=True
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to create user"
        )


# -------------------------------
# Get All Users
# -------------------------------
def get_users(db: Session):
    try:
        return db.query(User).all()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch users"
        )


# -------------------------------
# Get User by ID
# -------------------------------
def get_user_by_id(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# -------------------------------
# Update User
# -------------------------------
def update_user(db: Session, user_id: int, update_data: UserUpdate):
    try:
        user = db.query(User).filter(User.id == user_id).first()

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        # Check username uniqueness if updating
        if update_data.username and update_data.username != user.username:
            existing_user = db.query(User).filter(User.username == update_data.username).first()
            if existing_user:
                raise HTTPException(
                    status_code=400,
                    detail="Username already exists"
                )
            user.username = update_data.username

        # Update role
        if update_data.role is not None:
            user.role = update_data.role

        # Update status
        if update_data.is_active is not None:
            user.is_active = update_data.is_active

        db.commit()
        db.refresh(user)

        return user

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to update user"
        )


# -------------------------------
# Delete User
# -------------------------------
def delete_user(db: Session, user_id: int):
    try:
        user = db.query(User).filter(User.id == user_id).first()

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        db.delete(user)
        db.commit()

        return {"message": "User deleted successfully"}

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to delete user"
        )