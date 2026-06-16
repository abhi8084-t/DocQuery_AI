"""Tests for upload endpoint — Q10"""
import pytest
from fastapi.testclient import TestClient
from main import app
import io

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"

def test_upload_txt():
    content = b"This is a sample document about artificial intelligence and machine learning."
    res = client.post("/upload", files={"file": ("sample.txt", io.BytesIO(content), "text/plain")})
    assert res.status_code == 200
    data = res.json()
    assert data["success"] is True
    assert data["chunks_created"] >= 1

def test_upload_invalid_type():
    res = client.post("/upload", files={"file": ("file.xyz", io.BytesIO(b"data"), "application/octet-stream")})
    assert res.status_code == 400
