from pydantic import BaseModel, ConfigDict
from datetime import datetime

class DocumentBase(BaseModel):
    name: str

class DocumentCreate(DocumentBase):
    pass

class DocumentResponse(DocumentBase):
    id: str
    upload_timestamp: datetime
    
    model_config = ConfigDict(from_attributes=True)
