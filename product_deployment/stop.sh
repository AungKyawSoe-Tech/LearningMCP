#!/bin/bash
# Stop MCP Gateway Stack (WSL/Linux)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Stopping MCP Gateway Stack..."
docker-compose down

echo ""
echo "Stack stopped successfully"
echo ""
echo "To start again: ./deploy.sh"
echo "To remove all data: docker-compose down -v"
echo ""
