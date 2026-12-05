from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models import Document
from app.ingestion.storage import save_uploaded_file

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    saved_file = await save_uploaded_file(file)

    try:
        document = Document(
            original_filename=saved_file["original_filename"],
            storage_path=saved_file["storage_path"],
            checksum=saved_file["checksum"],
            processing_status="uploaded",
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return {
            "message": "Document uploaded successfully",
            "document": {
                "id": document.id,
                "original_filename": document.original_filename,
                "checksum": document.checksum,
                "processing_status": document.processing_status,
                "uploaded_at": document.uploaded_at,
            },
        }

    except Exception:
        db.rollback()
        Path(saved_file["storage_path"]).unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail="Could not save document record")


@router.get("/")
def list_documents(db: Session = Depends(get_db)):
    documents = (
        db.query(Document)
        .order_by(Document.uploaded_at.desc())
        .all()
    )

    return [
        {
            "id": document.id,
            "original_filename": document.original_filename,
            "document_type": document.document_type,
            "processing_status": document.processing_status,
            "checksum": document.checksum,
            "uploaded_at": document.uploaded_at,
        }
        for document in documents
    ]


@router.get("/{document_id}")
def get_document(document_id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == document_id).first()

    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")

    return {
        "id": document.id,
        "original_filename": document.original_filename,
        "document_type": document.document_type,
        "processing_status": document.processing_status,
        "checksum": document.checksum,
        "uploaded_at": document.uploaded_at,
    }
