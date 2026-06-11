from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db
from app.models.document import Document
from app.schemas.document import DocumentResponse

router = APIRouter()

@router.get("/", response_model=List[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    """
    Retrieve all uploaded documents metadata.
    """
    documents = db.query(Document).order_by(Document.upload_timestamp.desc()).all()
    return documents
