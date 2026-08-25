import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException, status
from app.core.config import settings
from app.services.ocr_service import ocr_service
from app.services.vector_service import vector_service

router = APIRouter()

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

@router.post("/upload", status_code=status.HTTP_200_OK)
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400, 
            detail="Only PDF documents are supported."
        )

    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
    
    try:
        # Save file locally
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # 1. Extract text using OCR pipeline
        extracted_pages = ocr_service.extract_text_from_pdf(file_path)
        
        # 2. Embed and index text chunks into Qdrant
        indexed_count = vector_service.store_document_chunks(
            filename=file.filename,
            chunks=extracted_pages
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to process document: {str(e)}"
        )

    return {
        "status": "indexed",
        "filename": file.filename,
        "total_pages": len(extracted_pages),
        "chunks_indexed": indexed_count,
        "message": "Document processed, embedded, and stored in Qdrant successfully."
    }