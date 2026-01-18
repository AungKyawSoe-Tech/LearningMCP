import requests
import os

# Test OpenAI (requires OPENAI_API_KEY in env)
def test_openai():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY not set. Skipping OpenAI test.")
        return
    payload = {
        "prompt": "What is the S&P 500?",
        "provider": "openai",
        "temperature": 0.2,
        "max_tokens": 32
    }
    resp = requests.post("http://localhost:8002/llm_query", json=payload)
    print("OpenAI:", resp.status_code, resp.json())

# Test Ollama (requires Ollama running locally)
def test_ollama():
    payload = {
        "prompt": "Summarize the latest market news.",
        "provider": "ollama",
        "temperature": 0.2,
        "max_tokens": 32
    }
    resp = requests.post("http://localhost:8002/llm_query", json=payload)
    print("Ollama:", resp.status_code, resp.json())

# Test Local LLM (custom endpoint)
def test_local_llm():
    payload = {
        "prompt": "Explain moving average crossover strategy.",
        "provider": "local-llm",
        "temperature": 0.2,
        "max_tokens": 32
    }
    resp = requests.post("http://localhost:8002/llm_query", json=payload)
    print("Local LLM:", resp.status_code, resp.json())

if __name__ == "__main__":
    test_openai()
    test_ollama()
    test_local_llm()
