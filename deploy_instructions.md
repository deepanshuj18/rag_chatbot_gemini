## Deploy Instructions

### Backend (FastAPI)
- Containerize with a minimal Python base image. Example Dockerfile outline:
```
FROM python:3.11-slim
WORKDIR /app
COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY backend /app
ENV PYTHONUNBUFFERED=1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```
- Provide environment variables at runtime for OpenAI and Pinecone.

### Frontend (Vite)
- Build: `npm run build`
- Serve via static hosting (e.g., NGINX, Netlify, Vercel). Configure `VITE_API_BASE_URL` accordingly.

### Pinecone
- Create index with dimension matching `text-embedding-3-small` (1536). Set pods per load.
- Use namespaces: `nec`, `wattmonk`, `general` for routing by intent.


