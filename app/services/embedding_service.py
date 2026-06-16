"""
Embedding Service — Q6
- Generates embeddings using sentence-transformers
- Stores embeddings in ChromaDB vector database
- Each chunk stored with metadata: document_id, filename, chunk_index
"""

from sentence_transformers import SentenceTransformer
import chromadb
from typing import List
from config import settings

# Initialize model once (loaded on startup)
_model = None
_client = None
_collection = None


def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        print(f"Loading embedding model: {settings.EMBED_MODEL}")
        _model = SentenceTransformer(settings.EMBED_MODEL)
    return _model


def get_collection():
    global _client, _collection
    if _collection is None:
        _client = chromadb.PersistentClient(path=settings.CHROMA_PATH)
        _collection = _client.get_or_create_collection(
            name=settings.CHROMA_COLLECTION,
            metadata={"hnsw:space": "cosine"}  # cosine similarity
        )
    return _collection


def store_chunks(
    chunks: List[str],
    document_id: str,
    filename: str
) -> int:
    """
    Generate embeddings for all chunks and store in ChromaDB.
    Returns number of chunks stored.
    """
    model = get_model()
    collection = get_collection()

    # Generate embeddings for all chunks at once (faster)
    embeddings = model.encode(chunks, show_progress_bar=False).tolist()

    # Prepare data for ChromaDB
    ids = [f"{document_id}_chunk_{i}" for i in range(len(chunks))]
    metadatas = [
        {
            "document_id": document_id,
            "filename": filename,
            "chunk_index": i,
            "chunk_text": chunk[:500]  # store preview in metadata
        }
        for i, chunk in enumerate(chunks)
    ]

    # Add to ChromaDB
    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=chunks,
        metadatas=metadatas
    )

    return len(chunks)


def delete_document_chunks(document_id: str):
    """Remove all chunks belonging to a document."""
    collection = get_collection()
    results = collection.get(where={"document_id": document_id})
    if results["ids"]:
        collection.delete(ids=results["ids"])


def get_all_document_ids() -> List[dict]:
    """Return unique documents stored in ChromaDB."""
    collection = get_collection()
    results = collection.get()
    seen = {}
    for meta in results.get("metadatas", []):
        doc_id = meta["document_id"]
        if doc_id not in seen:
            seen[doc_id] = meta
    return list(seen.values())
