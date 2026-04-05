"""
Dashboard Routes

Responsibilities:
- Expose dashboard analytics endpoints
- Connect routes → dashboard service
- Apply role-based access control (RBAC)

Access Rules:
- Viewer → allowed
- Analyst → allowed
- Admin → allowed
"""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.services import dashboard_service
from app.dependencies.role_checker import RoleChecker


# -------------------------------
# Initialize Router
# -------------------------------
router = APIRouter()


# -------------------------------
# Get Dashboard Summary
# -------------------------------
@router.get(
    "/summary",
    status_code=status.HTTP_200_OK
)
def get_dashboard_summary(
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["viewer", "analyst", "admin"]))
):
    """
    Get dashboard summary including:
    - total income
    - total expenses
    - net balance
    - category-wise totals
    - recent activity

    Accessible by all roles (Viewer, Analyst, Admin)
    """

    return dashboard_service.get_dashboard_summary(db)