"""
Record Service

Responsibilities:
- Handle all business logic for financial records
- Perform CRUD operations
- Apply filtering logic
- Ensure data consistency and validation

This layer should NOT contain HTTP logic (only business logic).
"""

from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import Optional, List
from datetime import date

from app.models.record_model import FinancialRecord
from app.schemas.record_schema import RecordCreate, RecordUpdate


# -------------------------------
# Create Record
# -------------------------------
def create_record(db: Session, record_data: RecordCreate):
    try:
        new_record = FinancialRecord(
            amount=record_data.amount,
            type=record_data.type,
            category=record_data.category,
            date=record_data.date,
            notes=record_data.notes
        )

        db.add(new_record)
        db.commit()
        db.refresh(new_record)

        return new_record

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to create record"
        )


# -------------------------------
# Get All Records (with filters)
# -------------------------------
def get_records(
    db: Session,
    type: Optional[str] = None,
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None
) -> List[FinancialRecord]:

    try:
        query = db.query(FinancialRecord)

        # Apply filters
        if type:
            query = query.filter(FinancialRecord.type == type)

        if category:
            query = query.filter(FinancialRecord.category == category)

        if start_date:
            query = query.filter(FinancialRecord.date >= start_date)

        if end_date:
            query = query.filter(FinancialRecord.date <= end_date)

        records = query.order_by(FinancialRecord.date.desc()).all()

        return records

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch records"
        )


# -------------------------------
# Get Single Record
# -------------------------------
def get_record_by_id(db: Session, record_id: int):
    record = db.query(FinancialRecord).filter(FinancialRecord.id == record_id).first()

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Record not found"
        )

    return record


# -------------------------------
# Update Record
# -------------------------------
def update_record(db: Session, record_id: int, update_data: RecordUpdate):
    try:
        record = db.query(FinancialRecord).filter(FinancialRecord.id == record_id).first()

        if not record:
            raise HTTPException(
                status_code=404,
                detail="Record not found"
            )

        # Update only provided fields
        if update_data.amount is not None:
            record.amount = update_data.amount

        if update_data.type is not None:
            record.type = update_data.type

        if update_data.category is not None:
            record.category = update_data.category

        if update_data.date is not None:
            record.date = update_data.date

        if update_data.notes is not None:
            record.notes = update_data.notes

        db.commit()
        db.refresh(record)

        return record

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to update record"
        )


# -------------------------------
# Delete Record
# -------------------------------
def delete_record(db: Session, record_id: int):
    try:
        record = db.query(FinancialRecord).filter(FinancialRecord.id == record_id).first()

        if not record:
            raise HTTPException(
                status_code=404,
                detail="Record not found"
            )

        db.delete(record)
        db.commit()

        return {"message": "Record deleted successfully"}

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to delete record"
        )