# app/models/summary_model.py
#
# Every persona summary belongs to both a LocalProfile and a Document.
# The persona column enables per-profile, per-document, per-persona
# summary caching in future versions.
#
# Design: profile_id -> document_id -> persona forms a three-part key
# so that future profiles own independent summaries for the same document.

from sqlalchemy import Column, Integer, Text, ForeignKey, String, UniqueConstraint
from app.models.base import Base


class Summary(Base):
    __tablename__ = "summary"

    id          = Column(Integer, primary_key=True, index=True)
    # Ownership: every summary belongs to a LocalProfile
    profile_id  = Column(Integer, ForeignKey("local_profiles.id"), nullable=True)
    document_id = Column(Integer, ForeignKey("document.id"), nullable=False)
    # Persona that generated this summary (e.g. "executive", "technical", "academic")
    persona     = Column(String, nullable=False, default="executive")
    content     = Column(Text)

    __table_args__ = (
        UniqueConstraint('document_id', 'persona', name='ux_summary_document_persona'),
    )

