# app/models/profile_model.py
#
# LocalProfile — the single owner of all locally stored application data.
#
# Version 1 supports exactly ONE LocalProfile.
# The schema is intentionally generic so future versions can support
# multiple profiles without any schema redesign.
#
# This is NOT authentication. There is no username, email, or password.

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.models.base import Base


class LocalProfile(Base):
    __tablename__ = "local_profiles"

    id           = Column(Integer, primary_key=True, index=True)
    profile_uuid = Column(String(36), unique=True, nullable=False, index=True)
    display_name = Column(String, nullable=True)          # optional human-readable label
    device_name  = Column(String, nullable=True)          # host machine name (informational)
    app_version  = Column(String, nullable=False, default="1.0.0")
    created_at   = Column(DateTime(timezone=True), server_default=func.now())
