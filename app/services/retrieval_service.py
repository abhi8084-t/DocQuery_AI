"""
Retrieval Service — Q7
- Converts user query into embedding
- Searches ChromaDB for top-k most similar chunks
- Returns chunks with similarity scores and metadata
"""

from typing import List
from app.models.schemas import SourceChunk
from app.services.embedding_service import get_model, get_collection
from config import settings


def retrieve_relevant_chunks(question: str, top_k: int = None) -> List[SourceChunk]:
    """
    Retrieve the most relevant document chunks for a given question.

    Steps:
    1. Encode the question into a vector
    2. Query ChromaDB using cosine similarity
    3. Return top-k results with scores
    """
    if top_k is None:
        top_k = settings.TOP_K

    model = get_model()
    collection = get_collection()

    # Encode the user's question
    query_embedding = model.encode([question]).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )

    chunks = []
    if not results["ids"] or not results["ids"][0]:
        return chunks

    for i, doc_id in enumerate(results["ids"][0]):
        meta = results["metadatas"][0][i]
        text = results["documents"][0][i]
        # Distance → similarity score (cosine: lower distance = higher similarity)
        distance = results["distances"][0][i]
        score = round(1 - distance, 4)

        chunks.append(SourceChunk(
            document_id=meta.get("document_id", ""),
            filename=meta.get("filename", ""),
            chunk_text=text,
            chunk_index=meta.get("chunk_index", i),
            score=score
        ))

    return chunks
