"""
Role Checker Dependency

Responsibilities:
- Enforce role-based access control (RBAC)
- Ensure only authorized users can access specific endpoints
- Keep authorization logic reusable and clean

NOTE:
- This uses a simple mock approach (user_id from query/header)
- Can be replaced with real authentication (JWT, OAuth) later
"""

from fastapi import Depends, HTTPException, status, Header
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models.user_model import User


# -------------------------------
# Get Current User (Mock Auth)
# -------------------------------
def get_current_user(
    x_user_id: Optional[int] = Header(None),  # Simulating auth via header
    db: Session = Depends(get_db)
) -> User:
    """
    Fetch current user based on user_id header

    Example:
    Headers → user_id: 1
    """

    if not x_user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User ID header missing"
        )

    user = db.query(User).filter(User.id == x_user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is inactive"
        )

    return user


# -------------------------------
# Role Checker Class
# -------------------------------
class RoleChecker:
    """
    Reusable role-based access control dependency

    Usage:
    Depends(RoleChecker(["admin"]))
    Depends(RoleChecker(["admin", "analyst"]))
    """

    def __init__(self, allowed_roles: List[str]):
        self.allowed_roles = allowed_roles

    def __call__(self, current_user: User = Depends(get_current_user)):
        """
        Called automatically by FastAPI dependency system
        """

        if current_user.role not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Allowed roles: {self.allowed_roles}"
            )

        return current_user  # return user if authorized