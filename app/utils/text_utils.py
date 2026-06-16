"""
Text Utility Helpers — Q4 Preprocessing
Cleans extracted raw text before chunking and embedding.
"""

import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Clean and normalize raw extracted text.

    Steps:
    1. Normalize Unicode characters (remove accents, etc)
    2. Replace non-printable/control characters with spaces
    3. Remove common artifacts (extra symbols, page markers)
    4. Normalize whitespace
    5. Remove very short lines (likely artifacts)
    """
    if not text:
        return ""

    # Normalize Unicode (handles accents, special chars)
    text = unicodedata.normalize("NFKD", text)
    
    # Replace problematic characters with spaces instead of removing them
    # This preserves text structure better than deletion
    text = re.sub(r"[^\x20-\x7E\n\t]", " ", text)

    # Remove lines that are just numbers or single chars (page numbers, artifacts)
    lines = text.split("\n")
    cleaned_lines = []
    for line in lines:
        stripped = line.strip()
        # Keep lines with at least 4 characters that aren't just whitespace/numbers
        if len(stripped) > 3 and not stripped.isdigit():
            cleaned_lines.append(stripped)

    text = "\n".join(cleaned_lines)

    # Normalize multiple whitespace to single space (but preserve line breaks)
    text = re.sub(r"[ \t]+", " ", text)
    
    # Normalize multiple newlines to max 2
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
