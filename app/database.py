"""
Database Configuration File

Responsibilities:
- Setup database connection (PostgreSQL)
- Create SQLAlchemy engine
- Provide session for DB operations
- Define Base class for models

This file is the backbone of all database interactions.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# -------------------------------
# DATABASE CONFIGURATION
# -------------------------------

# PostgreSQL connection string
# Format:
# postgresql://username:password@host:port/database_name

DATABASE_URL = "postgresql://postgres:aztec@localhost:5432/finance_backend_db"


# -------------------------------
# ENGINE SETUP
# -------------------------------

# Engine establishes connection between app and database
engine = create_engine(
    DATABASE_URL,
    echo=False  # Set True for SQL query logs (useful for debugging)
)


# -------------------------------
# SESSION CONFIGURATION
# -------------------------------

# Each request gets its own DB session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# -------------------------------
# BASE CLASS FOR MODELS
# -------------------------------

# All ORM models will inherit from this
Base = declarative_base()


# -------------------------------
# DEPENDENCY: GET DB SESSION
# -------------------------------

def get_db():
    """
    Dependency to provide DB session to routes

    Usage:
    db: Session = Depends(get_db)

    Ensures:
    - Each request gets isolated DB session
    - Session is closed after request
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()