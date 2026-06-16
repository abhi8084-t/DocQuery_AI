"""
LLM Service — Q8
- Builds a prompt from retrieved context chunks
- Calls Groq API (free, fast LLM)
- Returns the generated answer
"""

from groq import Groq
from typing import List
from app.models.schemas import SourceChunk
from config import settings

client = Groq(api_key=settings.GROQ_API_KEY)


def build_prompt(question: str, chunks: List[SourceChunk]) -> str:
    """
    Build a RAG prompt combining context + question.
    Optimized for token efficiency while maintaining quality.
    """
    context = "\n".join(
        f"[{chunk.filename}]: {chunk.chunk_text}"
        for i, chunk in enumerate(chunks)
    )

    prompt = f"""Answer the question using ONLY the provided context.
Rules:
- If the answer contains multiple items, use bullet points (- Item 1, - Item 2, etc.)
- Keep each point concise
- If not found, say "Not found in documents."

Context:
{context}

Question: {question}
Answer:"""
    return prompt


def generate_answer(question: str, chunks: List[SourceChunk]) -> str:
    """Call Groq LLM and return the generated answer."""
    if not chunks:
        return "No relevant documents found. Please upload documents first."

    prompt = build_prompt(question, chunks)

    response = client.chat.completions.create(
        model=settings.LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": "Extract information directly from context. Be concise."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=512  # Reduced to stay within rate limits
    )

    return response.choices[0].message.content.strip()
