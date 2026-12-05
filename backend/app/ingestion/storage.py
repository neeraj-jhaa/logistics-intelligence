import hashlib
import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".xlsx", ".csv"}
MAX_FILE_SIZE = 20 * 1024 * 1024


async def save_uploaded_file(file: UploadFile):
    original_filename = Path(file.filename or "").name

    if not original_filename:
        raise HTTPException(status_code=400, detail="Invalid filename")

    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file extension")

    content = await file.read(MAX_FILE_SIZE + 1)

    if not content:
        raise HTTPException(status_code=400, detail="Empty file")

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File exceeds 20 MB limit")

    checksum = hashlib.sha256(content).hexdigest()
    unique_filename = f"{uuid.uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / unique_filename

    file_path.write_bytes(content)

    return {
        "original_filename": original_filename,
        "storage_path": str(file_path),
        "checksum": checksum,
        "file_size": len(content),
        "extension": extension,
    }
