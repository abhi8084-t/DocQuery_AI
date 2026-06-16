"""
DocQuery AI — Streamlit Frontend
Connects to FastAPI backend at http://localhost:8000
"""

import streamlit as st
import requests

API = "http://127.0.0.1:8000"

# ── Page Config ──────────────────────────────────────────
st.set_page_config(
    page_title="DocQuery AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Dark background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(15, 17, 35, 0.85) !important;
    border-right: 1px solid rgba(255,255,255,0.07);
    backdrop-filter: blur(20px);
}
section[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

/* Main cards */
div[data-testid="stVerticalBlock"] > div {
    background: transparent;
}

/* Headings & Text */
h1, h2, h3, h4, h5, h6 { color: #ffffff !important; }
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stWidgetLabel"] p,
label,
.stCaption,
div[data-testid="stMarkdownContainer"] {
    color: #e2e8f0 !important;
}

/* Answer box */
.answer-box {
    background: rgba(139,92,246,0.08);
    border: 1px solid rgba(139,92,246,0.3);
    border-radius: 12px;
    padding: 20px 24px;
    margin-top: 16px;
    border-left: 4px solid #8b5cf6;
}
.answer-text {
    color: #cbd5e1;
    font-size: 0.95rem;
    line-height: 1.8;
    white-space: pre-wrap;
    word-wrap: break-word;
}

/* Source chip */
.source-chip {
    background: rgba(139,92,246,0.1);
    border: 1px solid rgba(139,92,246,0.2);
    border-radius: 10px;
    padding: 12px 16px;
    margin-bottom: 8px;
    font-size: 0.85rem;
    color: #cbd5e1 !important;
}

/* Expanders */
div[data-testid="stExpander"] {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 10px !important;
    margin-bottom: 8px !important;
}
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary * {
    color: #ffffff !important;
}
div[data-testid="stExpander"] details {
    border: none !important;
}

/* Success / Error */
.success-msg {
    background: rgba(16,185,129,0.1);
    border: 1px solid rgba(16,185,129,0.3);
    border-radius: 10px;
    padding: 12px 18px;
    color: #34d399;
    font-weight: 500;
}
.error-msg {
    background: rgba(239,68,68,0.1);
    border: 1px solid rgba(239,68,68,0.3);
    border-radius: 10px;
    padding: 12px 18px;
    color: #f87171;
    font-weight: 500;
}

/* Doc card */
.doc-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 14px 18px;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #e2e8f0;
}

/* Header transparency */
header[data-testid="stHeader"] {
    background: transparent !important;
}

/* Buttons and Form Submit Buttons */
.stButton > button,
div[data-testid="stFormSubmitButton"] button,
button[kind="secondaryFormSubmit"],
button[kind="primaryFormSubmit"] {
    background: linear-gradient(135deg, #8b5cf6, #7c3aed) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 10px 24px !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 15px rgba(139,92,246,0.3) !important;
    width: 100% !important;
}
.stButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(139,92,246,0.4) !important;
    color: #ffffff !important;
}

/* Input fields (Text Input, Text Area, etc) */
div[data-baseweb="input"],
div[data-baseweb="textarea"] {
    background-color: #ffffff !important;
    background: #ffffff !important;
    border: 1.5px solid rgba(139,92,246,0.3) !important;
    border-radius: 10px !important;
}
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    font-family: 'Inter', sans-serif !important;
}
div[data-baseweb="input"] input::placeholder,
div[data-baseweb="textarea"] textarea::placeholder {
    color: #64748b !important;
}
div[data-baseweb="input"]:focus-within,
div[data-baseweb="textarea"]:focus-within {
    border-color: #8b5cf6 !important;
    box-shadow: 0 0 0 3px rgba(139,92,246,0.2) !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.03) !important;
    border: 2px dashed rgba(139,92,246,0.4) !important;
    border-radius: 14px !important;
    padding: 20px !important;
}

/* Metric */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 16px 20px;
}

/* Divider */
hr { border-color: rgba(255,255,255,0.08) !important; }

/* Status dot */
.status-dot {
    display: inline-block;
    width: 8px; height: 8px;
    background: #10b981;
    border-radius: 50%;
    margin-right: 6px;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(16,185,129,0.4); }
    50% { box-shadow: 0 0 0 6px rgba(16,185,129,0); }
}
</style>
""", unsafe_allow_html=True)


# ── Helper Functions ─────────────────────────────────────
def check_backend():
    try:
        r = requests.get(f"{API}/health", timeout=3)
        return r.status_code == 200, r.json() if r.status_code == 200 else {}
    except:
        return False, {}


def upload_file(file):
    try:
        files = {"file": (file.name, file.getvalue(), file.type)}
        r = requests.post(f"{API}/upload", files=files, timeout=60)
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, {"detail": str(e)}


def ask_question(question, top_k=5):
    try:
        r = requests.post(
            f"{API}/query",
            json={"question": question, "top_k": top_k},
            timeout=60
        )
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, {"detail": str(e)}


def get_documents():
    try:
        r = requests.get(f"{API}/documents", timeout=10)
        return r.status_code == 200, r.json() if r.status_code == 200 else {}
    except Exception as e:
        return False, {}


def delete_document(doc_id):
    try:
        r = requests.delete(f"{API}/documents/{doc_id}", timeout=10)
        return r.status_code == 200
    except:
        return False


# ── Sidebar ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="display:flex; align-items:center; gap:12px; margin-bottom:8px;">
        <div style="width:40px;height:40px;background:linear-gradient(135deg,#8b5cf6,#6d28d9);
                    border-radius:10px;display:flex;align-items:center;justify-content:center;
                    font-size:1.2rem;box-shadow:0 4px 15px rgba(139,92,246,0.3);">📄</div>
        <div>
            <div style="font-size:1.1rem;font-weight:700;color:#fff;">DocQuery <span style="color:#8b5cf6;">AI</span></div>
            <div style="font-size:0.72rem;color:#64748b;">Intelligent Document Assistant</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Backend status
    is_up, health = check_backend()
    if is_up:
        st.markdown(f"""
        <div style="background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.25);
                    border-radius:10px;padding:10px 14px;font-size:0.82rem;color:#34d399;
                    display:flex;align-items:center;gap:8px;">
            <span class="status-dot"></span>
            Backend Connected
        </div>
        """, unsafe_allow_html=True)
        st.caption(f"🤖 Model: `{health.get('llm_model','N/A')}`")
        st.caption(f"🗄️ DB: `{health.get('vector_db','N/A')}`")
    else:
        st.error("❌ Backend Offline\nStart: `uvicorn main:app --reload`")

    st.divider()

    # Navigation
    st.markdown("**Navigation**")
    page = st.radio(
        "Select Page",
        ["📤 Upload Document", "💬 Ask Question", "🗂️ My Documents"],
        label_visibility="collapsed"
    )

    st.divider()
    st.caption("💡 **Tip:** Upload documents first, then ask questions about them.")


# ── Main Content ─────────────────────────────────────────

# ══════════════════════════════════════
# PAGE 1: UPLOAD
# ══════════════════════════════════════
if page == "📤 Upload Document":
    st.markdown("## 📤 Upload Document")
    st.markdown("Index your PDF, DOCX, TXT, or CSV files for AI-powered Q&A")
    st.divider()

    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["pdf", "docx", "txt", "csv"],
        help="Supported formats: PDF, DOCX, TXT, CSV",
        label_visibility="collapsed"
    )

    if uploaded_file:
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            st.info(f"📎 **{uploaded_file.name}** — {round(uploaded_file.size/1024, 1)} KB")
        with col2:
            if st.button("🚀 Upload & Index", use_container_width=True):
                with st.spinner("Indexing document... Please wait..."):
                    success, data = upload_file(uploaded_file)
                if success:
                    st.markdown(f"""
                    <div class="success-msg">
                        ✅ <strong>"{data.get('filename')}"</strong> indexed successfully!<br>
                        📦 {data.get('chunks_created', 0)} chunks created
                    </div>
                    """, unsafe_allow_html=True)
                    st.balloons()
                else:
                    st.markdown(f"""
                    <div class="error-msg">❌ {data.get('detail', 'Upload failed')}</div>
                    """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="text-align:center;padding:40px;color:#64748b;font-size:0.88rem;">
            ☝️ Drag & drop a file above or click to browse
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════
# PAGE 2: ASK QUESTION
# ══════════════════════════════════════
elif page == "💬 Ask Question":
    st.markdown("## 💬 Ask a Question")
    st.markdown("Ask anything about your indexed documents")
    st.divider()

    with st.form("query_form", clear_on_submit=False):
        question = st.text_input(
            "Your Question",
            placeholder="e.g. What is the main topic of this document?",
            label_visibility="collapsed"
        )
        col1, col2 = st.columns([4, 1])
        with col2:
            top_k = st.slider("Top K results", 1, 10, 5)
        submitted = st.form_submit_button("✨ Ask AI", use_container_width=True)

    if submitted and question.strip():
        with st.spinner("🤔 AI is thinking..."):
            success, data = ask_question(question.strip(), top_k)

        if success:
            # Answer
            st.markdown("### 🤖 Answer")
            # Use st.markdown to properly render formatted text (lists, bold, etc)
            answer_text = data.get('answer', 'No answer found.')
            st.markdown(f"""
            <div class="answer-box">
                <div class="answer-text">{answer_text}</div>
            </div>
            """, unsafe_allow_html=True)

            # Sources
            sources = data.get("sources", [])
            if sources:
                st.markdown("### 📌 Sources")
                for i, s in enumerate(sources):
                    score = round(s.get("score", 0) * 100, 1)
                    chunk_idx = s.get("chunk_index", 0)
                    filename = s.get('filename', 'Unknown')
                    preview = s.get("chunk_text", "").strip()
                    
                    # Take first 150 chars for cleaner preview
                    if len(preview) > 150:
                        preview = preview[:150] + "..."
                    
                    with st.expander(f"Source {i+1}: {filename} (Chunk {chunk_idx}) — {score}% match"):
                        st.markdown(f"""
                        <div class="source-chip">
                            <strong>Relevance Score:</strong> {score}%<br>
                            <strong>Content:</strong><br>
                            {preview}
                        </div>
                        """, unsafe_allow_html=True)
        else:
            st.error(f"❌ {data.get('detail', 'Query failed')}")

    elif submitted and not question.strip():
        st.warning("⚠️ Please enter a question.")


# ══════════════════════════════════════
# PAGE 3: DOCUMENTS
# ══════════════════════════════════════
elif page == "🗂️ My Documents":
    st.markdown("## 🗂️ Indexed Documents")
    st.markdown("Manage all your uploaded and indexed documents")
    st.divider()

    col_refresh, col_space = st.columns([1, 5])
    with col_refresh:
        if st.button("🔄 Refresh"):
            st.rerun()

    success, data = get_documents()

    if not success:
        st.error("❌ Could not load documents. Is the backend running?")
    else:
        docs = data.get("documents", [])
        if not docs:
            st.markdown("""
            <div style="text-align:center;padding:60px 20px;color:#64748b;">
                <div style="font-size:3rem;margin-bottom:16px;">📭</div>
                <p style="font-size:0.9rem;">No documents indexed yet.<br>Go to Upload to add your first document.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Stats
            st.markdown(f"**{len(docs)} document(s) indexed**")
            st.divider()

            for doc in docs:
                col1, col2, col3 = st.columns([3, 2, 1])
                with col1:
                    ext = doc.get("file_type", "?").upper()
                    st.markdown(f"**📄 {doc.get('filename', 'Unknown')}**")
                with col2:
                    st.caption(f"Type: `{ext}` | ID: `{doc.get('document_id','?')[:12]}...`")
                with col3:
                    if st.button("🗑️ Delete", key=f"del_{doc.get('document_id')}"):
                        if delete_document(doc.get("document_id")):
                            st.success("Deleted!")
                            st.rerun()
                        else:
                            st.error("Delete failed")
                st.divider()
