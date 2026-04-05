"""
Financial Record Model

Responsibilities:
- Define database structure for financial records
- Ensure data integrity using constraints
- Support efficient querying for analytics

Represents:
- Income / Expense entries
"""

from sqlalchemy import Column, Integer, String, Numeric, Date, CheckConstraint
from app.database import Base


class FinancialRecord(Base):
    """
    ORM model for financial records
    """

    __tablename__ = "financial_records"

    # -------------------------------
    # Primary Key
    # -------------------------------
    id = Column(Integer, primary_key=True, index=True)

    # -------------------------------
    # Financial Data
    # -------------------------------
    amount = Column(
        Numeric(12, 2),  # precise for money (avoid float issues)
        nullable=False
    )

    type = Column(
        String(10),
        nullable=False
    )

    category = Column(
        String(50),
        nullable=False,
        index=True  # improves filtering performance
    )

    date = Column(
        Date,
        nullable=False,
        index=True  # useful for sorting/filtering
    )

    notes = Column(
        String(255),
        nullable=True
    )

    # -------------------------------
    # Constraints (Data Integrity)
    # -------------------------------
    __table_args__ = (
        CheckConstraint("amount > 0", name="check_amount_positive"),
        CheckConstraint("type IN ('income', 'expense')", name="check_valid_type"),
    )