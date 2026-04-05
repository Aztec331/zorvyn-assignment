"""
Record Routes

Responsibilities:
- Expose API endpoints for financial records
- Connect routes → service layer
- Apply role-based access control (RBAC)
- Support filtering

Access Rules:
- Viewer → read only
- Analyst → read + filtering
- Admin → full CRUD
"""

from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date

from app.database import get_db
from app.schemas.record_schema import RecordCreate, RecordUpdate, RecordResponse
from app.services import record_service
from app.dependencies.role_checker import RoleChecker


# -------------------------------
# Initialize Router
# -------------------------------
router = APIRouter()


# -------------------------------
# Create Record (Admin only)
# -------------------------------
@router.post(
    "/",
    response_model=RecordResponse,
    status_code=status.HTTP_201_CREATED
)
def create_record(
    record_data: RecordCreate,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Create a financial record
    Only Admin can create records
    """
    return record_service.create_record(db, record_data)


# -------------------------------
# Get All Records (Viewer, Analyst, Admin)
# -------------------------------
@router.get(
    "/",
    response_model=List[RecordResponse],
    status_code=status.HTTP_200_OK
)
def get_records(
    type: Optional[str] = Query(None, description="Filter by type: income/expense"),
    category: Optional[str] = Query(None, description="Filter by category"),
    start_date: Optional[date] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[date] = Query(None, description="End date (YYYY-MM-DD)"),
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["viewer", "analyst", "admin"]))
):
    """
    Get all records with optional filters
    Accessible by Viewer, Analyst, and Admin
    """
    return record_service.get_records(db, type, category, start_date, end_date)


# -------------------------------
# Get Single Record (Viewer, Analyst, Admin)
# -------------------------------
@router.get(
    "/{record_id}",
    response_model=RecordResponse,
    status_code=status.HTTP_200_OK
)
def get_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["viewer", "analyst", "admin"]))
):
    """
    Get record by ID
    Accessible by Viewer, Analyst, and Admin
    """
    return record_service.get_record_by_id(db, record_id)


# -------------------------------
# Update Record (Admin only)
# -------------------------------
@router.put(
    "/{record_id}",
    response_model=RecordResponse,
    status_code=status.HTTP_200_OK
)
def update_record(
    record_id: int,
    update_data: RecordUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Update a financial record
    Only Admin can update records
    """
    return record_service.update_record(db, record_id, update_data)


# -------------------------------
# Delete Record (Admin only)
# -------------------------------
@router.delete(
    "/{record_id}",
    status_code=status.HTTP_200_OK
)
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(RoleChecker(["admin"]))
):
    """
    Delete a financial record
    Only Admin can delete records
    """
    return record_service.delete_record(db, record_id)