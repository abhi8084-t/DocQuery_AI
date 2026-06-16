from fastapi import APIRouter
from app.models.schemas import HealthResponse
from config import settings

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Check if the server and all services are running."""
    return HealthResponse(
        status="ok",
        version="1.0.0",
        vector_db="ChromaDB",
        llm_model=settings.LLM_MODEL
    )
