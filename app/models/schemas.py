from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class UploadResponse(BaseModel):
    success: bool
    message: str
    document_id: str
    filename: str
    chunks_created: int


class QueryRequest(BaseModel):
    question: str
    top_k: Optional[int] = 5


class SourceChunk(BaseModel):
    document_id: str
    filename: str
    chunk_text: str
    chunk_index: int
    score: float


class QueryResponse(BaseModel):
    question: str
    answer: str
    sources: List[SourceChunk]
    model_used: str


class DocumentInfo(BaseModel):
    document_id: str
    filename: str
    file_type: str
    chunk_count: int
    uploaded_at: str


class DocumentListResponse(BaseModel):
    total: int
    documents: List[DocumentInfo]


class DeleteResponse(BaseModel):
    success: bool
    message: str


class HealthResponse(BaseModel):
    status: str
    version: str
    vector_db: str
    llm_model: str
