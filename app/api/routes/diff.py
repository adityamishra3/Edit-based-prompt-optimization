from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.services.diff_service import DiffService
from app.schemas.diff import DiffCreate, DiffRead
from typing import List

# Create a router for diff-related endpoints
router = APIRouter(prefix="/diffs", tags=["diffs"])

@router.post("/", response_model=DiffRead, status_code=201)
def create_diff(diff_data: DiffCreate, db: Session = Depends(get_db)):
    """
    API endpoint to create a new diff.
    Uses dependency injection to get DB session.
    """
    service = DiffService(db)
    return service.create_diff(diff_data)

@router.get("/", response_model=List[DiffRead])
def get_diffs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    API endpoint to get all diffs with pagination.
    """
    service = DiffService(db)
    return service.get_all_diffs(skip=skip, limit=limit)

@router.get("/{diff_id}", response_model=DiffRead)
def get_diff(diff_id: int, db: Session = Depends(get_db)):
    """
    API endpoint to get a single diff by ID.
    """
    service = DiffService(db)
    return service.get_diff_by_id(diff_id)

@router.get("/user/{user_id}", response_model=List[DiffRead])
def get_user_diffs(user_id: str, db: Session = Depends(get_db)):
    """
    API endpoint to get all diffs for a specific user.
    Example of business logic in service layer.
    """
    service = DiffService(db)
    return service.get_user_diffs(user_id)

