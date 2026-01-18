"""
LLM/SLM Manager MCP Server
Provides endpoints for AI trading, educational features, and LLM/SLM orchestration.
"""


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import requests
import os

app = FastAPI(title="LLM/SLM Manager MCP Server")

# Supported LLM/SLM providers
SUPPORTED_PROVIDERS = ["openai", "ollama", "local-llm"]

class LLMRequest(BaseModel):
    prompt: str
    provider: str = "openai"
    temperature: float = 0.7
    max_tokens: int = 256
    system_prompt: Optional[str] = None

class LLMResponse(BaseModel):
    result: str
    provider: str

@app.post("/llm_query", response_model=LLMResponse)
def llm_query(req: LLMRequest):
    if req.provider not in SUPPORTED_PROVIDERS:
        raise HTTPException(status_code=400, detail=f"Provider {req.provider} not supported.")
    # OpenAI integration
    if req.provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise HTTPException(status_code=500, detail="OPENAI_API_KEY not set in environment.")
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": req.system_prompt or "You are a helpful trading assistant."},
                {"role": "user", "content": req.prompt}
            ],
            "temperature": req.temperature,
            "max_tokens": req.max_tokens
        }
        try:
            resp = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload, timeout=30)
            resp.raise_for_status()
            result = resp.json()["choices"][0]["message"]["content"]
            return LLMResponse(result=result, provider="openai")
        except Exception as e:
            print("[DEBUG] OpenAI provider error:", repr(e))
            raise HTTPException(status_code=500, detail=f"OpenAI API error: {e}")
    # Ollama integration (local LLM)
    if req.provider == "ollama":
        ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
        payload = {
            "model": "llama2",
            "prompt": req.prompt,
            "options": {"temperature": req.temperature, "num_predict": req.max_tokens}
        }
        try:
            resp = requests.post(ollama_url, json=payload, timeout=30)
            resp.raise_for_status()
            # Ollama streaming API returns lines, get the last one
            lines = resp.text.strip().splitlines()
            last = lines[-1] if lines else ""
            import json as _json
            result = _json.loads(last).get("response", "")
            return LLMResponse(result=result, provider="ollama")
        except Exception as e:
            print("[DEBUG] Ollama provider error:", repr(e))
            raise HTTPException(status_code=500, detail=f"Ollama API error: {e}")
    # Local LLM (custom endpoint)
    if req.provider == "local-llm":
        local_url = os.getenv("LOCAL_LLM_URL", "http://localhost:8003/generate")
        payload = {"prompt": req.prompt, "temperature": req.temperature, "max_tokens": req.max_tokens}
        try:
            resp = requests.post(local_url, json=payload, timeout=30)
            resp.raise_for_status()
            result = resp.json().get("result", "")
            return LLMResponse(result=result, provider="local-llm")
        except Exception as e:
            print("[DEBUG] Local LLM provider error:", repr(e))
            raise HTTPException(status_code=500, detail=f"Local LLM API error: {e}")
    raise HTTPException(status_code=500, detail="No valid provider handler.")

@app.get("/providers")
def list_providers():
    return {"supported_providers": SUPPORTED_PROVIDERS}

# To run: uvicorn llm_manager:app --reload
