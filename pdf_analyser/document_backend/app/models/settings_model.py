# app/models/settings_model.py
#
# ProfileSettings — application settings associated with a LocalProfile.
#
# All application settings belong to profile_id instead of being global.
# This allows future Local Profiles to maintain independent settings
# (e.g. theme preferences, default persona, AI model choices).

from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.models.base import Base


class ProfileSettings(Base):
    __tablename__ = "profile_settings"

    id              = Column(Integer, primary_key=True, index=True)
    profile_id      = Column(Integer, ForeignKey("local_profiles.id"), nullable=False, unique=True, index=True)
    theme           = Column(String, default="dark")
    default_persona = Column(String, default="executive")
    ai_model        = Column(String, default="qwen2.5:1.5b")
    custom_settings = Column(Text, nullable=True)  # JSON-encoded extra key/value configuration
    created_at      = Column(DateTime(timezone=True), server_default=func.now())
    updated_at      = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
