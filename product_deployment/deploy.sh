#!/bin/bash
# Deploy MCP Gateway Stack (WSL/Linux)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "======================================"
echo "  MCP Gateway Stack - Deployment"
echo "======================================"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "Warning: .env file not found"
    echo "Creating from template..."
    cp .env.example .env
    echo ""
    echo "Please edit .env with your API credentials before deploying"
    echo "Run: nano .env"
    exit 1
fi

echo "Starting MCP Gateway Stack..."
docker-compose up -d

echo ""
echo "Waiting for services to start..."
sleep 5

# Check health
echo ""
echo "Checking health status..."
if curl -s http://localhost:8080/health > /dev/null; then
    echo "✓ Gateway is responding"
else
    echo "⚠ Gateway not responding yet (may still be starting)"
fi

echo ""
echo "======================================"
echo "  Deployment complete!"
echo "======================================"
echo ""
echo "Services:"
echo "  Gateway:    http://localhost:8080"
echo "  PDF MCP:    http://localhost:9001"
echo "  Plane MCP:  http://localhost:9002"
echo "  BookStack:  http://localhost:9003"
echo ""
echo "Test health:"
echo "  curl http://localhost:8080/health"
echo ""
echo "View logs:"
echo "  docker-compose logs -f"
echo ""
echo "Stop stack:"
echo "  ./stop.sh"
echo ""
