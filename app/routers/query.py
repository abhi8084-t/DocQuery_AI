"""
Query Router — POST /query
Takes a question, retrieves relevant chunks, generates answer via LLM.
"""

from fastapi import APIRouter, HTTPException
from app.models.schemas import QueryRequest, QueryResponse
from app.services.retrieval_service import retrieve_relevant_chunks
from app.services.llm_service import generate_answer
from config import settings

router = APIRouter()


@router.post("", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    """
    Ask a question against all indexed documents.
    Returns an AI-generated answer with source references.
    """
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    top_k = request.top_k or settings.TOP_K

    # Step 1: Retrieve relevant chunks from vector DB
    chunks = retrieve_relevant_chunks(request.question, top_k=top_k)

    # Step 2: Generate answer from LLM using retrieved context
    try:
        answer = generate_answer(request.question, chunks)
    except Exception as e:
        error_msg = str(e)
        if "rate_limit" in error_msg.lower() or "413" in error_msg:
            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded. Please try again in a moment or reduce the number of retrieved chunks."
            )
        raise HTTPException(status_code=500, detail=f"LLM Error: {error_msg}")

    return QueryResponse(
        question=request.question,
        answer=answer,
        sources=chunks,
        model_used=settings.LLM_MODEL
    )
