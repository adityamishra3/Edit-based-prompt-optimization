from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class DiffBase(BaseModel):
    before_text: str
    after_text: str
    diff_text: Optional[str] = None
    editor_id: Optional[str] = None
    editor_email: Optional[str] = None
    editor_role: Optional[str] = None
    document_id: Optional[str] = None
    document_type: Optional[str] = None
    section_id: Optional[str] = None
    edit_source: Optional[str] = None
    edit_intent: Optional[str] = None
    session_id: Optional[str] = None
    edit_sequence: Optional[int] = None
    time_since_last_edit_ms: Optional[int] = None
    suggested_by_ai: Optional[bool] = None
    ai_model: Optional[str] = None
    accepted_ai_suggestion: Optional[bool] = None
    document_state_after_edit: Optional[str] = None
    created_at: Optional[datetime] = None

class DiffCreate(DiffBase):
    pass

class DiffRead(DiffBase):
    id: str

    class Config:
        orm_mode = True