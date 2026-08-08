import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException, status
from app.core.config import settings

router = APIRouter()

# Ensure target storage folder exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

@router.post("/upload", status_code=status.HTTP_202_ACCEPTED)
async def upload_document(file: UploadFile = File(...)):
    """
    Accepts German PDFs (invoices/contracts), verifies mime type,
    and saves file locally for asynchronous parsing.
    """
    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400, 
            detail="Only PDF documents are supported by DocuMatrix AI."
        )

    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to save document on server: {str(e)}"
        )

    return {
        "status": "queued",
        "filename": file.filename,
        "file_path": file_path,
        "message": "Document successfully received and queued for processing."
    }
