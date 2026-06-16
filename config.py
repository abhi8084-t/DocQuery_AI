from pydantic_settings import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    # LLM
    GROQ_API_KEY: str = "your-groq-api-key-here"
    LLM_MODEL: str = "llama3-8b-8192"  # free Groq model

    # Embeddings
    EMBED_MODEL: str = "all-MiniLM-L6-v2"  # sentence-transformers

    # Paths
    UPLOAD_DIR: str = "data/uploads"
    SAMPLE_DIR: str = "data/samples"
    CHROMA_PATH: str = "vector_store/chroma_db"
    CHROMA_COLLECTION: str = "rag_documents"

    # Chunking (optimized for resumes & documents, but token-efficient)
    CHUNK_SIZE: int = 600  # Medium chunks to balance context and token usage
    CHUNK_OVERLAP: int = 75  # Good overlap for better context

    # Retrieval (fewer results to stay within rate limits)
    TOP_K: int = 3  # Reduced to avoid exceeding Groq's free tier token limit

    class Config:
        env_file = ".env"

settings = Settings()

# Create dirs if not exist
Path(settings.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
Path(settings.SAMPLE_DIR).mkdir(parents=True, exist_ok=True)
Path(settings.CHROMA_PATH).mkdir(parents=True, exist_ok=True)
