"""
User Model

Responsibilities:
- Define database structure for users
- Enforce uniqueness and role constraints
- Support role-based access control (RBAC)

Represents:
- System users with roles (viewer, analyst, admin)
"""

from sqlalchemy import Column, Integer, String, Boolean, CheckConstraint
from app.database import Base


class User(Base):
    """
    ORM model for users
    """

    __tablename__ = "users"

    # -------------------------------
    # Primary Key
    # -------------------------------
    id = Column(Integer, primary_key=True, index=True)

    # -------------------------------
    # User Information
    # -------------------------------
    username = Column(
        String(50),
        unique=True,        # ensures no duplicate usernames
        nullable=False,
        index=True
    )

    role = Column(
        String(10),
        nullable=False
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    # -------------------------------
    # Constraints (Data Integrity)
    # -------------------------------
    __table_args__ = (
        CheckConstraint(
            "role IN ('viewer', 'analyst', 'admin')",
            name="check_valid_role"
        ),
    )