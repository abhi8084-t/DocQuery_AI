"""File utility helpers."""

import uuid
from pathlib import Path


def generate_doc_id() -> str:
    """Generate a short unique document ID."""
    return str(uuid.uuid4())[:8]


def get_file_extension(filename: str) -> str:
    """Return lowercase file extension."""
    return Path(filename).suffix.lower()


def is_allowed_file(filename: str, allowed: set) -> bool:
    """Check if file extension is in the allowed set."""
    return get_file_extension(filename) in allowed


def safe_filename(filename: str) -> str:
    """Remove unsafe characters from filename."""
    return "".join(c for c in filename if c.isalnum() or c in "._- ").strip()
