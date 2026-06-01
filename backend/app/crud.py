from sqlalchemy.orm import Session

from .models import Document

def create_document(
    db: Session,
    file_name: str,
    extracted_text: str
):

    document = Document(
        file_name=file_name,
        extracted_text=extracted_text
    )

    db.add(document)

    db.commit()

    db.refresh(document)

    return document

def get_documents(db: Session):
    return db.query(Document).all()

def get_document(
    db: Session,
    document_id: int
):
    return (
        db.query(Document)
        .filter(Document.id == document_id)
        .first()
    )