#!/bin/bash
# Start the PDF MCP Server

cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Start the server
echo "Starting PDF MCP Server on http://localhost:9001..."
python app.py
