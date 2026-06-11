from sqlalchemy import Column, String, DateTime
from app.database.session import Base
from datetime import datetime
import uuid

class Document(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    upload_timestamp = Column(DateTime, default=datetime.utcnow)
