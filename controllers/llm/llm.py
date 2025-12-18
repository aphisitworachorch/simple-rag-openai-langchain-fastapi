from fastapi import APIRouter

from services.ingestor.ingest import run_ingest
from services.retriever.rag_graph import rag_app
from type.request_body import RequestBody

router = APIRouter()

# Ask API (Post)
@router.post("/ask")
async def ask(req: RequestBody):
    result = rag_app.invoke(
        {"question": req.question}
    )
    return {"result": result["answer"]}

# Ingest API (Get)
@router.get("/ingest")
async def ingest():
    run_ingest()