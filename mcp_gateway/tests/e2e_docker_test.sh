#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIN="${1:-$ROOT/build/mcp_server}"

if [ ! -x "$BIN" ]; then
  echo "ERROR: binary not found or not executable: $BIN"
  exit 2
fi

cd "$ROOT/tests"

echo "Starting rag_server via docker-compose..."
docker-compose up -d --build

echo "Waiting for rag_server to become healthy..."
tries=0
until docker-compose ps | grep -q "Up" || [ $tries -ge 12 ]; do
  sleep 2
  tries=$((tries+1))
done

if [ $tries -ge 12 ]; then
  echo "rag_server failed to start"
  docker-compose logs
  docker-compose down
  exit 1
fi

echo "Starting mcp_server binary"
"$BIN" &
SERVER_PID=$!
echo "mcp_server pid: $SERVER_PID"

sleep 3

echo "Sending request to /query"
RESP=$(curl -s -X POST http://localhost:8080/query -H "Content-Type: application/json" -d '{"question":"What is the capital of France?"}') || true
echo "Response: $RESP"

# Basic validation
echo "$RESP" | grep -q 'RAG answer' || echo "$RESP" | grep -q '"answer"'
if [ $? -ne 0 ]; then
  echo "Unexpected response from server"
  kill $SERVER_PID || true
  docker-compose logs
  docker-compose down
  exit 1
fi

echo "E2E passed"
kill $SERVER_PID || true
docker-compose down
exit 0
