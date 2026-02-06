from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from datetime import datetime
from app.db import Base

class Diff(Base):
    __tablename__ = "diffs"

    id = Column(String, primary_key=True)

    before_text = Column(Text, nullable=False)
    after_text = Column(Text, nullable=False)
    diff_text = Column(Text)

    editor_id = Column(String)
    editor_email = Column(String)
    editor_role = Column(String)

    document_id = Column(String, index=True)
    document_type = Column(String)
    section_id = Column(String)

    edit_source = Column(String)
    edit_intent = Column(String)

    session_id = Column(String)
    edit_sequence = Column(Integer)
    time_since_last_edit_ms = Column(Integer)

    suggested_by_ai = Column(Boolean, default=False)
    ai_model = Column(String)
    accepted_ai_suggestion = Column(Boolean)

    document_state_after_edit = Column(String)

    created_at = Column(DateTime, default=datetime.now())
