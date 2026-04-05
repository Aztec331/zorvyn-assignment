"""
User Schemas

Responsibilities:
- Validate incoming user data (request)
- Define response structure
- Enforce role constraints
- Ensure clean and predictable API contracts
"""

from pydantic import BaseModel, Field
from typing import Optional, Literal


# -------------------------------
# Base Schema (shared fields)
# -------------------------------
class UserBase(BaseModel):
    """
    Shared fields for user
    """
    username: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Unique username (3–50 characters)"
    )


# -------------------------------
# Create User Schema (Request)
# -------------------------------
class UserCreate(UserBase):
    """
    Schema for creating a new user
    """
    role: Literal["viewer", "analyst", "admin"]


# -------------------------------
# Update User Schema (Partial Update)
# -------------------------------
class UserUpdate(BaseModel):
    """
    Schema for updating user (partial update allowed)
    """
    username: Optional[str] = Field(
        None,
        min_length=3,
        max_length=50
    )
    role: Optional[Literal["viewer", "analyst", "admin"]]
    is_active: Optional[bool]


# -------------------------------
# Response Schema
# -------------------------------
class UserResponse(UserBase):
    """
    Schema returned in API responses
    """
    id: int
    role: str
    is_active: bool

    class Config:
        from_attributes = True  # Enables compatibility with SQLAlchemy models