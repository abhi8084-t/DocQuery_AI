"""
Chunking Service — Q5
Strategy: Sliding window with overlap.
- Splits text into chunks of CHUNK_SIZE words
- Each chunk overlaps with previous by CHUNK_OVERLAP words
- Overlap ensures context is not lost at chunk boundaries
"""

from typing import List
from config import settings


def chunk_text(text: str) -> List[str]:
    """
    Split text into overlapping chunks.

    Why overlap?
    If a sentence spans two chunks, overlap ensures
    the retrieval system can still find it fully.

    Example:
        chunk_size=500, overlap=50
        Chunk 1: words 0-499
        Chunk 2: words 450-949  (50 word overlap)
        Chunk 3: words 900-1399
    """
    words = text.split()
    chunks = []
    chunk_size = settings.CHUNK_SIZE
    overlap = settings.CHUNK_OVERLAP

    if len(words) <= chunk_size:
        # Short document — just one chunk
        return [text.strip()]

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]
        chunk = " ".join(chunk_words)
        chunks.append(chunk.strip())

        # Move forward by (chunk_size - overlap) to create overlap
        start += chunk_size - overlap

        # Stop if we've covered everything
        if end >= len(words):
            break

    return chunks
