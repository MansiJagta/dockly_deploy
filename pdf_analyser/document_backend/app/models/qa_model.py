# app/models/qa_model.py
#
# Every Q&A record (chat history entry) belongs to a LocalProfile and
# a Document. The profile_id column enables future multi-profile
# isolation of chat history without schema redesign.
#
# Future schema hierarchy:
#   LocalProfile -> Document -> QA (chat history)

from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey, String
from sqlalchemy.sql import func
from app.models.base import Base


class QA(Base):
    __tablename__ = "qa"

    id          = Column(Integer, primary_key=True, index=True)
    # Ownership: every chat record belongs to a LocalProfile
    profile_id  = Column(Integer, ForeignKey("local_profiles.id"), nullable=True)
    document_id = Column(Integer, ForeignKey("document.id"), nullable=False)
    persona     = Column(String, nullable=True, default="executive")
    question    = Column(Text)
    answer      = Column(Text)
    asked_at    = Column(DateTime(timezone=True), server_default=func.now())

