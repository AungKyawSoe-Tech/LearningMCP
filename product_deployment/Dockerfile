# Multi-stage build for C++ Gateway
FROM gcc:13 as gateway-builder

WORKDIR /build

# Install build dependencies
RUN apt-get update && apt-get install -y \
    cmake \
    libcurl4-openssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy C++ source code
COPY mcp_gateway/ /build/mcp_gateway/
COPY CMakeLists.txt /build/
COPY config.json /build/

# Build the gateway
RUN mkdir -p /build/build && cd /build/build \
    && cmake .. \
    && make -j$(nproc)

# Final runtime image
FROM python:3.11-slim

WORKDIR /app

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libcurl4 \
    curl \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# Copy compiled gateway binary
COPY --from=gateway-builder /build/build/mcp_server /app/mcp_server
COPY --from=gateway-builder /build/config.json /app/config.json

# Copy Python MCP servers
COPY pdf_mcp_server/ /app/pdf_mcp_server/
COPY plane_mcp_server/ /app/plane_mcp_server/
COPY bookstack_mcp_server/ /app/bookstack_mcp_server/

# Install Python dependencies
RUN pip install --no-cache-dir \
    fastapi==0.109.0 \
    uvicorn[standard]==0.27.0 \
    pydantic==2.5.3 \
    httpx==0.26.0 \
    python-dotenv==1.0.0 \
    pdfplumber==0.11.0 \
    pytesseract==0.3.10 \
    Pillow==10.2.0 \
    requests==2.31.0

# Create startup script
RUN echo '#!/bin/bash\n\
set -e\n\
\n\
echo "Starting MCP Gateway Stack..."\n\
\n\
# Start PDF MCP Server\n\
echo "Starting PDF MCP Server on port 9001..."\n\
cd /app/pdf_mcp_server && python -m src.pdf_mcp_server.app &\n\
PDF_PID=$!\n\
\n\
# Start Plane MCP Server\n\
echo "Starting Plane MCP Server on port 9002..."\n\
cd /app/plane_mcp_server && python -m src.plane_mcp_server.app &\n\
PLANE_PID=$!\n\
\n\
# Start BookStack MCP Server\n\
echo "Starting BookStack MCP Server on port 9003..."\n\
cd /app/bookstack_mcp_server && python -m src.bookstack_mcp_server.app &\n\
BOOKSTACK_PID=$!\n\
\n\
# Wait for services to start\n\
sleep 3\n\
\n\
# Start C++ Gateway\n\
echo "Starting MCP Gateway on port 8080..."\n\
cd /app && ./mcp_server &\n\
GATEWAY_PID=$!\n\
\n\
echo ""\n\
echo "=== MCP Gateway Stack Started ==="\n\
echo "Gateway:    http://localhost:8080"\n\
echo "PDF MCP:    http://localhost:9001"\n\
echo "Plane MCP:  http://localhost:9002"\n\
echo "BookStack:  http://localhost:9003"\n\
echo ""\n\
echo "Health check: curl http://localhost:8080/health"\n\
echo ""\n\
\n\
# Wait for any process to exit\n\
wait -n\n\
\n\
# Kill all processes if one exits\n\
kill $PDF_PID $PLANE_PID $BOOKSTACK_PID $GATEWAY_PID 2>/dev/null\n\
' > /app/start.sh && chmod +x /app/start.sh

# Expose ports
EXPOSE 8080 9001 9002 9003

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8080/health || exit 1

# Start all services
CMD ["/app/start.sh"]
