from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import DateTime

from datetime import datetime

from .database import Base

class Document(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    file_name = Column(String)

    upload_date = Column(
        DateTime,
        default=datetime.utcnow
    )

    extracted_text = Column(Text)