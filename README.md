# GenAI Agentic Micro-SaaS

Production-style educational micro-SaaS to explain GenAI, RAG, Agentic AI, tool calling, memory, and streaming traces.

## Stack
- Next.js App Router + TypeScript + Tailwind
- FastAPI backend
- LangGraph orchestration
- FAISS + Sentence Transformers RAG
- SSE streaming

## Run Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

## Run Frontend
```bash
cd frontend
npm install
cp .env.local.example .env.local
npm run dev
```

Open http://localhost:3000

Default `LLM_PROVIDER=demo`, so it runs without API keys.
