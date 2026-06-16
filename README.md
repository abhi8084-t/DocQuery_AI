# RAG Project — FastAPI

Retrieval-Augmented Generation system to extract answers from your documents using AI.

## Tech Stack
- **Backend**: FastAPI + Uvicorn
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **Vector DB**: ChromaDB
- **LLM**: Groq (llama3-8b-8192) — FREE
- **Document Support**: PDF, DOCX, TXT, CSV

## Setup

### 1. Clone & Install
```bash
git clone <your-repo-url>
cd DocQuery_AI
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### 2. Set API Key
Get free API key from https://console.groq.com

Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your-actual-groq-api-key
```

### 3. Run Backend Server
```bash
uvicorn main:app --reload
```
Backend runs on: http://localhost:8000

### 4. Run Frontend (in another terminal)
```bash
streamlit run frontend/streamlit_app.py
```
Frontend runs on: http://localhost:8501

### 5. Access
- **Streamlit UI**: http://localhost:8501
- **API Docs**: http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Server status |
| POST | /upload | Upload document |
| POST | /query | Ask a question |
| GET | /documents | List all docs |
| DELETE | /documents/{id} | Delete a doc |

## Project Structure
```
rag-fastapi/
├── main.py                  # FastAPI entry point
├── config.py                # Settings
├── app/
│   ├── routers/             # API routes
│   ├── services/            # Business logic
│   ├── models/              # Pydantic schemas
│   └── utils/               # Helpers
├── data/                    # Uploaded files
├── vector_store/            # ChromaDB
├── frontend/                # HTML UI
└── tests/                   # Test files
```
