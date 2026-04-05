"""
Dashboard Service

Responsibilities:
- Compute aggregated financial insights
- Provide summary data for dashboard
- Keep logic separate from routes (clean architecture)
"""

from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.record_model import FinancialRecord
from fastapi import HTTPException


def get_dashboard_summary(db: Session):
    """
    Returns:
    - total income
    - total expenses
    - net balance
    - category-wise totals
    - recent records
    """

    try:
        # -------------------------------
        # Total Income
        # -------------------------------
        total_income = (
            db.query(func.coalesce(func.sum(FinancialRecord.amount), 0))
            .filter(FinancialRecord.type == "income")
            .scalar()
        )

        # -------------------------------
        # Total Expenses
        # -------------------------------
        total_expense = (
            db.query(func.coalesce(func.sum(FinancialRecord.amount), 0))
            .filter(FinancialRecord.type == "expense")
            .scalar()
        )

        # Convert to float (important for JSON response)
        total_income = float(total_income)
        total_expense = float(total_expense)

        # -------------------------------
        # Net Balance
        # -------------------------------
        net_balance = total_income - total_expense

        # -------------------------------
        # Category-wise Totals
        # -------------------------------
        category_totals = (
            db.query(
                FinancialRecord.category,
                func.coalesce(func.sum(FinancialRecord.amount), 0).label("total")
            )
            .group_by(FinancialRecord.category)
            .all()
        )

        category_data = [
            {
                "category": category,
                "total": float(total)
            }
            for category, total in category_totals
        ]

        # -------------------------------
        # Recent Activity (last 5 records)
        # -------------------------------
        recent_records = (
            db.query(FinancialRecord)
            .order_by(FinancialRecord.date.desc())
            .limit(5)
            .all()
        )

        recent_data = [
            {
                "id": record.id,
                "amount": float(record.amount),
                "type": record.type,
                "category": record.category,
                "date": record.date,
                "notes": record.notes,
            }
            for record in recent_records
        ]

        # -------------------------------
        # Final Response
        # -------------------------------
        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "net_balance": net_balance,
            "category_totals": category_data,
            "recent_activity": recent_data
        }

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error generating dashboard summary"
        )