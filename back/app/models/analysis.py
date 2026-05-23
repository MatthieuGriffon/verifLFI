import uuid
from sqlalchemy import Column, String, DateTime, Text, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base

class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    source_text = Column(Text, nullable=False)
    result = Column(Text, nullable=True)
    verdict = Column(String(50), nullable=True)  # ex: "VRAI", "FAUX", "TROMPEUR"
    mode = Column(String(20), nullable=False)  # "manuel" ou "rss"
    created_at = Column(DateTime(timezone=True), server_default=func.now())