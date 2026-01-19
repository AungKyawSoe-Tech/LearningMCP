# API and Data Contract Plan: Dual Mock Trading Agents, RAG Server, RL Trainer

## 1. TimesFM Agent API
- **Endpoint:** `/forecast`
- **Method:** POST
- **Request:**
  ```json
  {
    "symbol": "AAPL",
    "historical_prices": [float],
    "features": { ... },
    "horizon": 10
  }
  ```
- **Response:**
  ```json
  {
    "symbol": "AAPL",
    "forecast": [float],
    "confidence": [float],
    "meta": { ... }
  }
  ```

## 2. RAG Agent API
- **Endpoint:** `/rag_forecast`
- **Method:** POST
- **Request:**
  ```json
  {
    "symbol": "AAPL",
    "historical_prices": [float],
    "features": { ... },
    "horizon": 10,
    "context_sources": ["bookstack", "pdf", "api"],
    "user_query": "What is the outlook for AAPL?"
  }
  ```
- **Response:**
  ```json
  {
    "symbol": "AAPL",
    "forecast": [float],
    "confidence": [float],
    "context_used": [ ... ],
    "meta": { ... }
  }
  ```

## 3. RL Trainer API
- **Endpoint:** `/train`
- **Method:** POST
- **Request:**
  ```json
  {
    "agent_type": "timesfm" | "rag",
    "trade_history": [ { "timestamp": ..., "action": ..., "reward": ... } ],
    "hyperparams": { ... }
  }
  ```
- **Response:**
  ```json
  {
    "agent_type": "rag",
    "policy_update": { ... },
    "metrics": { "reward": ..., "loss": ... }
  }
  ```

## 4. Common Data Contracts
- **Forecast:** List of floats (predicted prices or returns)
- **Confidence:** List of floats (per-step confidence)
- **Trade History:** List of trade actions, timestamps, rewards
- **Context Used:** List of context sources and snippets
- **Policy Update:** RL policy weights or parameters

## 5. Error Handling
- All endpoints return HTTP 4xx/5xx with `{ "error": "..." }` on failure.

---

This plan ensures all agents and servers can communicate clearly and supports future extensibility. Next: GUI update planning or implementation scaffolding.
