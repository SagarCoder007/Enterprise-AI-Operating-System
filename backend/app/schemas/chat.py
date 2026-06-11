from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List

class ChatRequest(BaseModel):
    question: str

class SourceDetail(BaseModel):
    document_name: str
    page: int
    text: str

class ChatResponse(BaseModel):
    answer: str
    sources: List[SourceDetail]

class ChatHistoryResponse(BaseModel):
    id: str
    question: str
    answer: str
    timestamp: datetime
    
    model_config = ConfigDict(from_attributes=True)
