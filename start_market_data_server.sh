#!/bin/bash
# Start the Market Data MCP server for deployment
# Usage: ./start_market_data_server.sh [host] [port]

HOST=${1:-0.0.0.0}
PORT=${2:-8001}

# Activate the virtual environment
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/tfm_integration"
source ../.venv/bin/activate

# Start the server using the venv python
exec python -m uvicorn market_data_server:app --host $HOST --port $PORT --workers 1
