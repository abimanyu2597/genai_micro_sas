import asyncio, json
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import StreamingResponse
from app.schemas.models import PromptRequest, RagQuery, AgentRequest
from app.services.llm import llm_service
from app.rag.store import rag_store
from app.agents.graph import run_agent
router = APIRouter()
@router.post("/generate")
def generate(req: PromptRequest):
    return {"answer": llm_service.complete(f"Mode: {req.mode}\nPrompt: {req.prompt}"), "trace":[{"step":"Input","status":"done","detail":"Prompt received."},{"step":"LLM","status":"done","detail":"Response generated."}]}
@router.post("/rag/upload")
async def upload(file: UploadFile = File(...)):
    return rag_store.add_file(file.filename, await file.read())
@router.post("/rag/query")
def rag_query(req: RagQuery):
    chunks=rag_store.search(req.question,4); context="\n\n".join(c["text"] for c in chunks)
    answer=llm_service.complete(f"Answer using retrieved context.\n\nContext:\n{context}\n\nQuestion:{req.question}")
    return {"answer":answer,"chunks":chunks,"trace":[{"step":"Vector Search","status":"done","detail":f"Retrieved {len(chunks)} chunks."},{"step":"Grounded Answer","status":"done","detail":"Generated grounded answer."}]}
@router.post("/agent/run")
def agent_run(req: AgentRequest):
    result=run_agent(req.goal, req.tools, req.memory); return {"answer":result["answer"],"trace":result["trace"]}
@router.get("/agent/stream")
async def stream_agent(goal: str, tools: str = "calculator,rag"):
    selected=[x.strip() for x in tools.split(",") if x.strip()]
    async def events():
        for step in [{"step":"Planner","detail":"Breaking the goal into steps."},{"step":"Retriever","detail":"Checking RAG context."},{"step":"Tool Use","detail":"Preparing observations."},{"step":"Final Answer","detail":"Generating final response."}]:
            yield f"data: {json.dumps({'type':'trace', **step})}\n\n"; await asyncio.sleep(.45)
        result=run_agent(goal, selected, True)
        yield f"data: {json.dumps({'type':'answer','answer':result['answer'],'trace':result['trace']})}\n\n"
    return StreamingResponse(events(), media_type="text/event-stream")
