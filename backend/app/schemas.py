from pydantic import BaseModel
from datetime import datetime

class DocumentResponse(BaseModel):

    id: int
    file_name: str
    upload_date: datetime
    extracted_text: str

    class Config:
        from_attributes = True