"""
Upload Router — POST /upload
Accepts PDF, DOCX, TXT, CSV files.
Pipeline: Save → Extract → Chunk → Embed → Store
"""

import uuid
import shutil
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.schemas import UploadResponse
from app.services.ingestion_service import extract_text
from app.services.chunking_service import chunk_text
from app.services.embedding_service import store_chunks
from app.utils.text_utils import clean_text
from config import settings

router = APIRouter()

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt", ".csv"}


@router.post("", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document and index it into the vector database.
    Supported: PDF, DOCX, TXT, CSV
    """
    # Validate file extension
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"File type '{ext}' not supported. Allowed: {ALLOWED_EXTENSIONS}"
        )

    # Generate unique document ID
    document_id = str(uuid.uuid4())[:8]
    save_path = Path(settings.UPLOAD_DIR) / f"{document_id}_{file.filename}"

    # Save file to disk
    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Step 1: Extract raw text
        raw_text = extract_text(str(save_path))
        if not raw_text.strip():
            raise HTTPException(status_code=422, detail="Could not extract text from document.")

        # Step 2: Clean text
        cleaned_text = clean_text(raw_text)

        # Step 3: Chunk text
        chunks = chunk_text(cleaned_text)

        # Step 4: Generate embeddings and store in ChromaDB
        chunks_stored = store_chunks(chunks, document_id, file.filename)

        return UploadResponse(
            success=True,
            message=f"Document indexed successfully.",
            document_id=document_id,
            filename=file.filename,
            chunks_created=chunks_stored
        )

    except Exception as e:
        # Cleanup saved file on error
        save_path.unlink(missing_ok=True)
        raise HTTPException(status_code=500, detail=str(e))
