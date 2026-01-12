# MCP Gateway - Multi-Service Router

## Overview

The MCP Gateway is a C++ routing layer that forwards requests to multiple Python-based MCP servers. It acts as a unified entry point for AI agents to access different backend services.

## Architecture

```
┌─────────────────────────────────────────────┐
│       AI Assistant (Claude/Copilot)         │
└─────────────────────────────────────────────┘
                    ↓ HTTP
┌─────────────────────────────────────────────┐
│    C++ MCP GATEWAY (Port 8080)              │
│    - Request routing                        │
│    - Health checking                        │
│    - Service discovery                      │
└─────────────────────────────────────────────┘
    ↓              ↓              ↓
HTTP:9001     HTTP:9002     HTTP:9003
    ↓              ↓              ↓
┌──────────┐ ┌──────────┐ ┌──────────┐
│ PDF MCP  │ │ Plane    │ │BookStack │
│ FastAPI  │ │ FastAPI  │ │ FastAPI  │
└──────────┘ └──────────┘ └──────────┘
```

## Features

✅ **Dynamic Service Registry**
- Configure services in `config.json`
- Enable/disable services without recompilation
- Per-service timeout configuration

✅ **Health Monitoring**
- `/health` endpoint shows status of all services
- Automatic health checks before routing
- Graceful degradation when services are down

✅ **Protocol Support**
- HTTP (port 8080) - Primary interface
- TCP (port 5000) - Low-level protocol
- CoAP (port 5683) - IoT devices

✅ **Request Forwarding**
- Automatic routing based on endpoint path
- JSON request/response handling
- Error handling and reporting

## Configuration

Edit `config.json`:

```json
{
  "http_port": 8080,
  "tcp_port": 5000,
  "coap_port": 5683,
  "services": {
    "pdf": {
      "url": "http://localhost:9001",
      "enabled": true,
      "timeout_ms": 300000,
      "endpoints": ["/pdf/upload", "/pdf/url", "/pdf/batch"]
    },
    "plane": {
      "url": "http://localhost:9002",
      "enabled": false,
      "timeout_ms": 30000,
      "endpoints": ["/issues/list", "/issues/create"]
    }
  }
}
```

## Building

### Prerequisites

```bash
# Ubuntu/Debian
sudo apt-get install build-essential cmake libcurl4-openssl-dev

# Windows (with vcpkg)
vcpkg install curl nlohmann-json cpp-httplib
```

### Build Steps

```bash
mkdir build
cd build
cmake ..
make
```

## Running

### 1. Start MCP Services

```bash
# Terminal 1: PDF MCP Server
cd pdf_mcp_server
python app.py  # Port 9001

# Terminal 2: Plane MCP Server (when ready)
cd plane_mcp_server
python app.py  # Port 9002

# Terminal 3: BookStack MCP Server (when ready)
cd bookstack_mcp_server
python app.py  # Port 9003
```

### 2. Start Gateway

```bash
cd build
./mcp_server
```

Output:
```
Starting MCP Gateway...
Configuration loaded successfully
HTTP Port: 8080
TCP Port: 5000
CoAP Port: 5683
Loaded 3 MCP services
Loaded MCP service: pdf at http://localhost:9001
Loaded MCP service: plane at http://localhost:9002
Loaded MCP service: bookstack at http://localhost:9003
MCP Gateway listening on port 8080
```

## API Endpoints

### Health Check

```bash
curl http://localhost:8080/health
```

Response:
```json
{
  "status": "healthy",
  "services": {
    "pdf": {
      "url": "http://localhost:9001",
      "status": "up"
    },
    "plane": {
      "url": "http://localhost:9002",
      "status": "down"
    }
  }
}
```

### PDF MCP Routes

**Upload PDF:**
```bash
curl -X POST http://localhost:8080/mcp/pdf/upload \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/doc.pdf"}'
```

**Process from URL:**
```bash
curl -X POST http://localhost:8080/mcp/pdf/url \
  -H "Content-Type: application/json" \
  -d '{"url": "https://arxiv.org/pdf/2301.00001.pdf"}'
```

**Batch Processing:**
```bash
curl -X POST http://localhost:8080/mcp/pdf/batch \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://example.com/doc1.pdf", "https://example.com/doc2.pdf"]}'
```

### Plane MCP Routes (when implemented)

**List Issues:**
```bash
curl -X POST http://localhost:8080/mcp/plane/issues/list \
  -H "Content-Type: application/json" \
  -d '{"project_id": "123", "status": "open"}'
```

**Create Issue:**
```bash
curl -X POST http://localhost:8080/mcp/plane/issues/create \
  -H "Content-Type: application/json" \
  -d '{"title": "Bug fix", "description": "Fix PDF parsing"}'
```

### BookStack MCP Routes (when implemented)

**Create Page:**
```bash
curl -X POST http://localhost:8080/mcp/bookstack/pages/create \
  -H "Content-Type: application/json" \
  -d '{"title": "API Docs", "content": "# API Reference\\n..."}'
```

**Get Page:**
```bash
curl -X POST http://localhost:8080/mcp/bookstack/pages/get \
  -H "Content-Type: application/json" \
  -d '{"page_id": "42"}'
```

## Testing

### Test PDF Service (Available Now)

```bash
# 1. Start PDF MCP server
cd pdf_mcp_server
python app.py

# 2. Start gateway (new terminal)
cd build
./mcp_server

# 3. Test through gateway (new terminal)
curl -X POST http://localhost:8080/mcp/pdf/url \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"}'
```

### Health Check

```bash
curl http://localhost:8080/health | jq
```

## Error Handling

**Service Not Configured:**
```json
{
  "error": "Plane service not configured or not enabled"
}
```

**Service Down:**
```json
{
  "error": "Request failed: Connection refused"
}
```

**Timeout:**
```json
{
  "error": "Request failed: Timeout was reached"
}
```

## Performance

**Gateway Overhead:**
- C++ routing: < 1ms latency
- curl forwarding: ~2-5ms
- Total overhead: ~5-10ms

**Timeout Configuration:**
- PDF service: 300s (5 min) - for large files
- Plane service: 30s - for API calls
- BookStack service: 30s - for API calls

## Adding New Services

1. **Update config.json:**
```json
"github": {
  "url": "http://localhost:9004",
  "enabled": true,
  "timeout_ms": 30000,
  "endpoints": ["/repos/list", "/prs/list"]
}
```

2. **Add routing in main.cpp:**
```cpp
svr.Post("/mcp/github/repos/list", [&](const httplib::Request& req, httplib::Response& res) {
    auto it = config.services.find("github");
    if (it == config.services.end() || !it->second.enabled) {
        json error;
        error["error"] = "GitHub service not configured";
        res.status = 503;
        res.set_content(error.dump(), "application/json");
        return;
    }
    
    std::string service_url = it->second.url + "/repos/list";
    std::string response = forward_to_service(service_url, req.body, it->second.timeout_ms);
    res.set_content(response, "application/json");
});
```

3. **Rebuild:**
```bash
cd build
make
./mcp_server
```

## Troubleshooting

**Gateway won't start:**
- Check if port 8080 is available: `netstat -an | grep 8080`
- Verify config.json is valid JSON
- Check build output for errors

**Service marked as "down":**
- Verify service is running: `curl http://localhost:9001/`
- Check service logs for errors
- Ensure correct URL in config.json

**Requests timing out:**
- Increase timeout_ms in config.json
- Check service performance
- Monitor system resources

## Future Enhancements

- [ ] Load balancing across multiple service instances
- [ ] Circuit breaker pattern for failing services
- [ ] Request/response caching
- [ ] WebSocket support for real-time updates
- [ ] Metrics and monitoring dashboard
- [ ] Authentication and API keys
- [ ] Rate limiting per client

## Related Documentation

- [PDF MCP Server](pdf_mcp_server/README.md)
- [Plane MCP Server](product_ideas/plane_mcp_server.md)
- [BookStack MCP Server](product_ideas/bookstack_mcp_server.md)
