#!/bin/bash
# Quick test of deployed MCP Gateway Stack

set -e

echo ""
echo "=== MCP Gateway Stack - Quick Test ==="
echo ""

BASE_URL="http://localhost:8080"
ALL_PASSED=true

# Test 1: Gateway Health
echo "1. Testing Gateway Health..."
if curl -sf "$BASE_URL/health" > /dev/null; then
    echo "   ✓ Gateway responding"
    curl -s "$BASE_URL/health" | jq -r '.services | to_entries[] | "   - \(.key): \(.value.status)"' 2>/dev/null || true
else
    echo "   ✗ Gateway not responding"
    ALL_PASSED=false
fi

# Test 2: PDF MCP Direct
echo ""
echo "2. Testing PDF MCP (direct)..."
if curl -sf "http://localhost:9001/" > /dev/null; then
    echo "   ✓ PDF MCP responding"
else
    echo "   ✗ PDF MCP not responding"
    ALL_PASSED=false
fi

# Test 3: Plane MCP Direct
echo ""
echo "3. Testing Plane MCP (direct)..."
if curl -sf "http://localhost:9002/" > /dev/null; then
    echo "   ✓ Plane MCP responding"
else
    echo "   ✗ Plane MCP not responding"
    ALL_PASSED=false
fi

# Test 4: BookStack MCP Direct
echo ""
echo "4. Testing BookStack MCP (direct)..."
if curl -sf "http://localhost:9003/" > /dev/null; then
    echo "   ✓ BookStack MCP responding"
else
    echo "   ✗ BookStack MCP not responding"
    ALL_PASSED=false
fi

# Test 5: Gateway Routing (PDF)
echo ""
echo "5. Testing Gateway Routing (PDF via Gateway)..."
if curl -sf -X POST "$BASE_URL/mcp/pdf/url" \
    -H "Content-Type: application/json" \
    -d '{"url":"https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"}' \
    > /dev/null; then
    echo "   ✓ PDF processing via gateway works"
else
    echo "   ✗ Gateway routing failed"
    ALL_PASSED=false
fi

# Summary
echo ""
echo "========================================"
if [ "$ALL_PASSED" = true ]; then
    echo "  All tests passed! ✓"
else
    echo "  Some tests failed"
    echo "  Check logs: docker-compose logs -f"
fi
echo "========================================"
echo ""
