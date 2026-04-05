"""
User Routes

Responsibilities:
- Expose API endpoints for user operations
- Connect routes → service layer
- Apply role-based access control (RBAC)
"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.user_schema import UserCreate, UserUpdate, UserResponse
from app.services import user_service
from app.dependencies.role_checker import RoleChecker


# -------------------------------
# Initialize Router
# -------------------------------
router = APIRouter()


# -------------------------------
# Create User (Admin only)
# -------------------------------
@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Create a new user
    Only accessible by Admin
    """
    return user_service.create_user(db, user_data)


# -------------------------------
# Get All Users (Admin only)
# -------------------------------
@router.get(
    "/",
    response_model=List[UserResponse],
    status_code=status.HTTP_200_OK
)
def get_users(
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Get all users
    Only accessible by Admin
    """
    return user_service.get_users(db)


# -------------------------------
# Get User by ID (Admin only)
# -------------------------------
@router.get(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Get user details by ID
    Only accessible by Admin
    """
    return user_service.get_user_by_id(db, user_id)


# -------------------------------
# Update User (Admin only)
# -------------------------------
@router.put(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def update_user(
    user_id: int,
    update_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Update user details
    Only accessible by Admin
    """
    return user_service.update_user(db, user_id, update_data)


# -------------------------------
# Delete User (Admin only)
# -------------------------------
@router.delete(
    "/{user_id}",
    status_code=status.HTTP_200_OK
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Delete user
    Only accessible by Admin
    """
    return user_service.delete_user(db, user_id)