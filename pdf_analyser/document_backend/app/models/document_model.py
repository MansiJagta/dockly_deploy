# app/models/document_model.py
#
# Every document belongs to a LocalProfile.
# Duplicate detection is scoped per profile via a composite unique
# constraint on (profile_id, hash) — enforced at the application layer
# for SQLite compatibility. The column-level unique=True has been removed
# so future multi-profile databases do not reject cross-profile same hashes.

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.models.base import Base


class Document(Base):
    __tablename__ = "document"

    id              = Column(Integer, primary_key=True, index=True)
    filename        = Column(String)
    path            = Column(String)
    file_type       = Column(String)
    size_kb         = Column(Integer)
    # hash is no longer globally unique — uniqueness is per (profile_id, hash)
    # enforced at the application layer in the upload route.
    hash            = Column(String, index=True)
    status          = Column(String, default="uploaded")
    workspace_id    = Column(String, nullable=True)
    content_summary = Column(Text, nullable=True)
    error_message   = Column(Text, nullable=True)
    # FK references local_profiles — every document belongs to a LocalProfile
    profile_id      = Column(Integer, ForeignKey("local_profiles.id"), nullable=True)
    upload_time     = Column(DateTime(timezone=True), server_default=func.now())
