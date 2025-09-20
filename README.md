## RAG Chatbot (FastAPI + React + Pinecone)

### Backend
- FastAPI app in `backend/app`
- Endpoints:
  - POST `/ingest`: upload PDFs, chunks, embeds via OpenAI, upserts to Pinecone
  - POST `/query`: intent classify, retrieve from Pinecone, answer via GPT-4/GPT-4o-mini
- Conversation memory is kept in-memory by `utils/memory.py` keyed by `user_id`.

Setup:
1) Create and fill `backend/.env` (see `.env.example`).
2) `cd backend && python -m venv .venv && .venv/Scripts/activate` (Windows) then `pip install -r requirements.txt`.
3) `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`.

### Frontend
- React + Vite + Tailwind in `frontend`
- Pages: `ChatPage.jsx`, `Settings.jsx`
- Components: `UploadModal.jsx`, `SourcesPanel.jsx`

Setup:
1) Create `frontend/.env` with `VITE_API_BASE_URL=http://localhost:8000`.
2) `cd frontend && npm i && npm run dev`.

### Pinecone
- Provide `PINECONE_API_KEY`, `PINECONE_INDEX`, and (if required) `PINECONE_ENVIRONMENT` in backend `.env`.

### Notes
- Chunk size ~500 tokens with 50 overlap via whitespace token proxy.
- Intent: keyword-based to route to namespaces: `nec`, `wattmonk`, `general`.
- LLM fallback: "Not found in documents." when context missing.


