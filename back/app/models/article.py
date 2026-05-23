import uuid
from sqlalchemy import Column, String, DateTime, Text, ForeignKey, func, Boolean
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base

class Article(Base):
    __tablename__ = "articles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    feed_id = Column(UUID(as_uuid=True), ForeignKey("rss_feeds.id"), nullable=False)
    url = Column(String, nullable=False)
    url_hash = Column(String, unique=True, nullable=False)  # pour déduplication
    title = Column(String, nullable=True)
    content = Column(Text, nullable=True)
    analyzed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())