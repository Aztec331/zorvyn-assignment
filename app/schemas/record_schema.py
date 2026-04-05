"""
Financial Record Schemas

Responsibilities:
- Validate financial record input
- Ensure correct data types (amount, date, etc.)
- Define clean API response structure
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import date


# -------------------------------
# Base Schema
# -------------------------------
class RecordBase(BaseModel):
    amount: float = Field(..., gt=0, description="Amount must be greater than 0")
    type: str = Field(..., description="income or expense")
    category: str = Field(..., min_length=2, max_length=50)
    date: date
    notes: Optional[str] = None


# -------------------------------
# Create Record
# -------------------------------
class RecordCreate(RecordBase):
    pass


# -------------------------------
# Update Record
# -------------------------------
class RecordUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0)
    type: Optional[str]
    category: Optional[str]
    date: Optional[date]
    notes: Optional[str]


# -------------------------------
# Response Schema
# -------------------------------
class RecordResponse(RecordBase):
    id: int

    class Config:
        from_attributes = True