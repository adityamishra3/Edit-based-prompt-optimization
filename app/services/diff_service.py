
from sqlalchemy.orm import Session
from app.models.diff import Diff
from app.schemas.diff import DiffCreate, DiffRead
from typing import List
from fastapi import HTTPException

class DiffService:
    """
    Service layer for Diff - handles both business logic and DB operations.
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_diff(self, diff_data: DiffCreate) -> DiffRead:
        """
        Create a new diff with validation.
        """
        # Business logic: validate data
        if not diff_data.original_text or not diff_data.edited_text:
            raise HTTPException(status_code=400, detail="Original and edited text are required")
        
        # Create and save to DB
        diff = Diff(**diff_data.dict())
        self.db.add(diff)
        self.db.commit()
        self.db.refresh(diff)
        
        return DiffRead.from_orm(diff)
    
    def get_diff_by_id(self, diff_id: int) -> DiffRead:
        """Get a diff by ID."""
        diff = self.db.query(Diff).filter(Diff.id == diff_id).first()
        if not diff:
            raise HTTPException(status_code=404, detail="Diff not found")
        return DiffRead.from_orm(diff)
    
    def get_all_diffs(self, skip: int = 0, limit: int = 100) -> List[DiffRead]:
        """Get all diffs with pagination."""
        diffs = self.db.query(Diff).offset(skip).limit(limit).all()
        return [DiffRead.from_orm(diff) for diff in diffs]
    
    def get_user_diffs(self, user_id: str) -> List[DiffRead]:
        """Get all diffs for a specific user."""
        diffs = self.db.query(Diff).filter(Diff.user_id == user_id).all()
        return [DiffRead.from_orm(diff) for diff in diffs]