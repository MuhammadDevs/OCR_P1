import os

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends

from sqlalchemy.orm import Session

from ..database import SessionLocal

from ..crud import (
    create_document,
    get_documents,
    get_document
)

from ..services.ocr_service import (
    extract_text_from_pdf
)

router = APIRouter()

UPLOAD_DIR = "app/uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)

def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    print("UPLOAD STARTED")

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    print("PDF SAVED")

    extracted_text = extract_text_from_pdf(file_path)

    print("OCR COMPLETED")

    print("TEXT LENGTH:", len(extracted_text))

    document = create_document(
        db,
        file.filename,
        extracted_text
    )

    print("DATABASE SAVED")

    print("DOCUMENT ID:", document.id)

    return {
         "message": "Document uploaded successfully",
        "id": document.id,
        "extracted_text": extracted_text,
    }
