#!/bin/bash
# Start all MCP servers in one container
set -e

# Start TimesFM MCP Server (port 8000)
echo "Starting TimesFM MCP Server on port 8000..."
uvicorn tfm_integration.server:app --host 0.0.0.0 --port 8000 &
TIMESFM_PID=$!

# Start Market Data MCP Server (port 8001)
echo "Starting Market Data MCP Server on port 8001..."
uvicorn tfm_integration.market_data_server:app --host 0.0.0.0 --port 8001 &
MARKETDATA_PID=$!

# Start LLM/SLM Manager MCP Server (port 8002)
echo "Starting LLM/SLM Manager MCP Server on port 8002..."
uvicorn llm_manager:app --host 0.0.0.0 --port 8002 &
LLM_PID=$!

# Wait for any process to exit
wait -n

# Kill all if any exits
kill $TIMESFM_PID $MARKETDATA_PID $LLM_PID 2>/dev/null
