"""Tests for query endpoint — Q10"""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_query_empty_question():
    res = client.post("/query", json={"question": ""})
    assert res.status_code == 400

def test_query_returns_structure():
    res = client.post("/query", json={"question": "What is AI?", "top_k": 3})
    assert res.status_code == 200
    data = res.json()
    assert "answer" in data
    assert "sources" in data
    assert "question" in data
