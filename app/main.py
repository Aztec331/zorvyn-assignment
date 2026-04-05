"""
Main entry point of the Finance Backend Application

Responsibilities:
- Initialize FastAPI app
- Include all route modules
- Setup database tables
- Configure global settings (CORS, metadata, etc.)

This file should remain CLEAN and minimal.
No business logic should be written here.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Database
from app.database import engine, Base

# Import models so SQLAlchemy registers them
from app.models import user_model, record_model

# Import routers
from app.routes.user_routes import router as user_router
from app.routes.record_routes import router as record_router
from app.routes.dashboard_routes import router as dashboard_router


# -------------------------------
# Initialize FastAPI Application
# -------------------------------
app = FastAPI(
    title="Finance Data Processing API",
    description="Backend system for managing financial records with role-based access control",
    version="1.0.0"
)


# -------------------------------
# CORS Configuration (for frontend)
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------------
# Create Database Tables
# -------------------------------
# This will create tables if they do not exist
Base.metadata.create_all(bind=engine)


# -------------------------------
# Include Routers
# -------------------------------
app.include_router(user_router, prefix="/users", tags=["Users"])
app.include_router(record_router, prefix="/records", tags=["Financial Records"])
app.include_router(dashboard_router, prefix="/dashboard", tags=["Dashboard"])


# -------------------------------
# Root Endpoint (Health Check)
# -------------------------------
@app.get("/", status_code=200)
def root():
    """
    Health check endpoint
    Used to verify that API is running
    """
    return {
        "message": "Finance Backend API is running successfully"
    }


# -------------------------------
# Global Exception Handler (Optional Enhancement)
# -------------------------------
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    Catch unexpected server errors
    Prevents exposing internal errors to client
    """
    return {
        "detail": "Internal Server Error. Please try again later."
    }