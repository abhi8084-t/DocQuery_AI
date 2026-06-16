"""
Documents Router
GET  /documents       — list all indexed documents
DELETE /documents/{id} — remove a document and its chunks
"""

from fastapi import APIRouter, HTTPException
from app.models.schemas import DocumentListResponse, DocumentInfo, DeleteResponse
from app.services.embedding_service import get_all_document_ids, delete_document_chunks

router = APIRouter()


@router.get("", response_model=DocumentListResponse)
async def list_documents():
    """Return all documents currently indexed in the vector database."""
    docs_meta = get_all_document_ids()
    documents = []
    for meta in docs_meta:
        documents.append(DocumentInfo(
            document_id=meta.get("document_id", ""),
            filename=meta.get("filename", "unknown"),
            file_type=meta.get("filename", "").split(".")[-1].upper(),
            chunk_count=0,  # Could query ChromaDB for exact count
            uploaded_at="N/A"
        ))
    return DocumentListResponse(total=len(documents), documents=documents)


@router.delete("/{document_id}", response_model=DeleteResponse)
async def delete_document(document_id: str):
    """Delete a document and all its chunks from the vector database."""
    try:
        delete_document_chunks(document_id)
        return DeleteResponse(
            success=True,
            message=f"Document {document_id} deleted successfully."
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
