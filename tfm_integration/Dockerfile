# Dockerfile for TimesFM MCP Server (FastAPI + TimesFM)
FROM python:3.11-slim

WORKDIR /app

# System dependencies for torch, numpy, etc.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy TimesFM source and integration server
COPY timesfm/ /app/timesfm/
COPY tfm_integration/server.py /app/server.py

# Install TimesFM and all dependencies
RUN pip install --upgrade pip && \
    pip install uv && \
    pip install fastapi uvicorn pandas requests && \
    pip install -e ./timesfm[torch]

# Expose the default port
EXPOSE 8000

# Start the TimesFM MCP server
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]
