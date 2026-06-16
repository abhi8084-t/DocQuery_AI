"""
Ingestion Service — Q3 & Q4
Supports: PDF, DOCX, TXT, CSV
Extracts and preprocesses raw text from documents.
"""

import pdfplumber
import docx
import pandas as pd
from pathlib import Path


def extract_text(file_path: str) -> str:
    """Extract raw text from a document based on its file type."""
    path = Path(file_path)
    ext = path.suffix.lower()

    if ext == ".pdf":
        return _extract_pdf(file_path)
    elif ext == ".docx":
        return _extract_docx(file_path)
    elif ext == ".txt":
        return _extract_txt(file_path)
    elif ext == ".csv":
        return _extract_csv(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")


def _extract_pdf(file_path: str) -> str:
    """Extract text from PDF using pdfplumber."""
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            page_text = page.extract_text()
            if page_text:
                text += f"\n[Page {page_num + 1}]\n{page_text}"
    return text.strip()


def _extract_docx(file_path: str) -> str:
    """Extract text from DOCX using python-docx."""
    doc = docx.Document(file_path)
    paragraphs = []
    for para in doc.paragraphs:
        if para.text.strip():
            paragraphs.append(para.text.strip())
    # Also extract tables
    for table in doc.tables:
        for row in table.rows:
            row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
            if row_text:
                paragraphs.append(row_text)
    return "\n".join(paragraphs)


def _extract_txt(file_path: str) -> str:
    """Extract text from plain TXT file."""
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().strip()


def _extract_csv(file_path: str) -> str:
    """Convert CSV rows to readable text format."""
    df = pd.read_csv(file_path)
    lines = []
    for _, row in df.iterrows():
        line = ", ".join(f"{col}: {val}" for col, val in row.items() if pd.notna(val))
        lines.append(line)
    return "\n".join(lines)
