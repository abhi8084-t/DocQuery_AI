"""Unit tests for core services — Q10"""
from app.services.chunking_service import chunk_text
from app.utils.text_utils import clean_text
from app.services.ingestion_service import _extract_txt
import tempfile, os

def test_clean_text_removes_noise():
    raw = "Hello!!!\n\n\n   World   \n1\n2\n\nThis is clean text."
    cleaned = clean_text(raw)
    assert "Hello!!!" in cleaned
    assert "\n\n\n" not in cleaned

def test_chunking_short_text():
    text = "Short text that fits in one chunk."
    chunks = chunk_text(text)
    assert len(chunks) == 1

def test_chunking_long_text():
    text = " ".join([f"word{i}" for i in range(1200)])
    chunks = chunk_text(text)
    assert len(chunks) > 1

def test_chunking_overlap():
    text = " ".join([f"w{i}" for i in range(600)])
    chunks = chunk_text(text)
    # Last word of chunk 1 should appear in chunk 2 (overlap)
    last_words_c1 = set(chunks[0].split()[-60:])
    first_words_c2 = set(chunks[1].split()[:60])
    assert len(last_words_c1 & first_words_c2) > 0

def test_extract_txt():
    with tempfile.NamedTemporaryFile(suffix=".txt", mode="w", delete=False) as f:
        f.write("Hello from test file.")
        path = f.name
    text = _extract_txt(path)
    os.unlink(path)
    assert "Hello from test file." in text
