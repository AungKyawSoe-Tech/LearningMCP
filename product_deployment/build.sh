#!/bin/bash
# Build and deploy MCP Gateway Stack (WSL/Linux)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "======================================"
echo "  MCP Gateway Stack - Build & Deploy"
echo "======================================"
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "Error: Docker is not running"
    echo "Please start Docker Desktop and try again"
    exit 1
fi

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env created - please edit it with your API credentials"
fi

echo "Building Docker image..."
docker-compose build

echo ""
echo "======================================"
echo "  Build complete!"
echo "======================================"
echo ""
echo "To start the stack:"
echo "  ./deploy.sh"
echo ""
echo "To configure API credentials:"
echo "  Edit .env file and restart"
echo ""
