from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
import uvicorn

app = FastAPI()


class RagRequest(BaseModel):
    question: str


@app.post("/rag")
async def rag_endpoint(payload: RagRequest) -> Dict[str, str]:
    # Minimal deterministic response for testing
    q = payload.question.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Empty question")
    # Simulate retrieval + generation
    context = "SIMULATED_DOC: Model Context Protocol (MCP) is a minimal protocol for model context exchange."
    answer = f"RAG answer for: '{q}'\n\nContext used:\n{context}"
    return {"answer": answer}
    

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=9000, log_level="info")