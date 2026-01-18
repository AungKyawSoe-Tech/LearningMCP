# Unified Dockerfile for All MCP Servers (TimesFM, Market Data, LLM/SLM Manager)
FROM python:3.11-slim

WORKDIR /app

# System dependencies for torch, numpy, etc.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy all relevant source code
COPY timesfm/ /app/timesfm/
COPY tfm_integration/ /app/tfm_integration/
COPY llm_manager.py /app/llm_manager.py

# Install TimesFM and all dependencies
RUN pip install --upgrade pip && \
    pip install uv && \
    pip install fastapi uvicorn pandas requests && \
    pip install -e ./timesfm[torch]

# Expose all service ports
EXPOSE 8000 8001 8002

# Copy and set startup script
COPY start_all_mcp.sh /app/start_all_mcp.sh
RUN chmod +x /app/start_all_mcp.sh

CMD ["/app/start_all_mcp.sh"]
