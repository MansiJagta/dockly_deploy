from sqlalchemy import Column, Integer, Text, ForeignKey
from app.models.base import Base

class Embedding(Base):
    __tablename__ = "embedding"
    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("document.id"))
    vector_data = Column(Text) 
