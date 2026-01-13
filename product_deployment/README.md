# MCP Gateway Stack - Docker Deployment

Complete Docker deployment package for the MCP Gateway with all services in a single container.

## What's Included

**Single Docker container with:**
- ✅ C++ MCP Gateway (port 8080)
- ✅ PDF MCP Server (port 9001)
- ✅ Plane MCP Server (port 9002)
- ✅ BookStack MCP Server (port 9003)
- ✅ Multi-protocol support (HTTP/TCP/CoAP)

## Quick Start

### Windows (PowerShell)

```powershell
cd product_deployment

# Build the Docker image
.\build.ps1

# Deploy the stack
.\deploy.ps1

# Stop the stack
.\stop.ps1
```

### Linux/WSL (Bash)

```bash
cd product_deployment

# Make scripts executable
chmod +x *.sh

# Build the Docker image
./build.sh

# Deploy the stack
./deploy.sh

# Stop the stack
./stop.sh
```

## Configuration

### API Credentials (Optional)

Edit `.env` file to configure Plane and BookStack API access:

```env
# Plane API (optional - leave empty if not using)
PLANE_API_URL=http://your-plane-instance.com/api
PLANE_API_KEY=your_api_key

# BookStack API (optional - leave empty if not using)
BOOKSTACK_URL=http://your-bookstack.com
BOOKSTACK_TOKEN_ID=your_token_id
BOOKSTACK_TOKEN_SECRET=your_token_secret
```

**Note:** PDF MCP works without any configuration!

## Testing

### 1. Check Health

```bash
curl http://localhost:8080/health
```

Expected response:
```json
{
  "status": "healthy",
  "services": {
    "pdf": {"status": "up", "url": "http://localhost:9001"},
    "plane": {"status": "up", "url": "http://localhost:9002"},
    "bookstack": {"status": "up", "url": "http://localhost:9003"}
  }
}
```

### 2. Test PDF Processing

```powershell
curl -X POST http://localhost:8080/mcp/pdf/url `
  -H "Content-Type: application/json" `
  -d '{"url": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"}'
```

### 3. Test Direct Service Access

```bash
# PDF MCP
curl http://localhost:9001/

# Plane MCP
curl http://localhost:9002/

# BookStack MCP
curl http://localhost:9003/
```

## Architecture

```
┌─────────────────────────────────────────┐
│      Docker Container (Single)          │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │   C++ MCP Gateway (Port 8080)      │ │
│  └────────────────────────────────────┘ │
│              ↓         ↓         ↓       │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐│
│  │ PDF MCP  │ │ Plane    │ │BookStack ││
│  │ (9001)   │ │ (9002)   │ │ (9003)   ││
│  │ Python   │ │ Python   │ │ Python   ││
│  └──────────┘ └──────────┘ └──────────┘│
└─────────────────────────────────────────┘
```

## Ports

- **8080** - MCP Gateway (HTTP)
- **9001** - PDF MCP Server
- **9002** - Plane MCP Server
- **9003** - BookStack MCP Server
- **5000** - Gateway TCP (optional)
- **5683** - Gateway CoAP (optional)

## Management Commands

### View Logs

```bash
# All logs
docker-compose logs -f

# Specific service
docker logs mcp-gateway-stack
```

### Restart

```bash
docker-compose restart
```

### Update Configuration

1. Edit `.env` file
2. Restart: `docker-compose restart`

### Rebuild After Code Changes

```bash
# Windows
.\build.ps1
.\stop.ps1
.\deploy.ps1

# Linux/WSL
./build.sh
./stop.sh
./deploy.sh
```

### Complete Cleanup

```bash
# Stop and remove everything (including volumes)
docker-compose down -v

# Remove image
docker rmi product_deployment_mcp-gateway-stack
```

## Troubleshooting

### Container won't start

```bash
# Check logs
docker-compose logs

# Check if ports are available
netstat -ano | findstr "8080"
```

### Health check fails

```bash
# Wait 30-40 seconds for all services to start
docker-compose ps

# Check individual service health
curl http://localhost:9001/
curl http://localhost:9002/
curl http://localhost:9003/
```

### Plane/BookStack not working

- Check if `.env` has correct API credentials
- Verify external Plane/BookStack instances are accessible
- These services are optional - PDF MCP works independently

## Production Deployment

### Using Pre-built Image

1. Build once: `./build.ps1` or `./build.sh`
2. Save image: `docker save -o mcp-gateway.tar product_deployment_mcp-gateway-stack`
3. Transfer to server
4. Load image: `docker load -i mcp-gateway.tar`
5. Deploy: `docker-compose up -d`

### Environment Variables

Set via `.env` file or Docker environment:

```yaml
environment:
  - PLANE_API_URL=https://plane.company.com/api
  - PLANE_API_KEY=${PLANE_API_KEY}
  - BOOKSTACK_URL=https://docs.company.com
  - BOOKSTACK_TOKEN_ID=${BOOKSTACK_TOKEN_ID}
  - BOOKSTACK_TOKEN_SECRET=${BOOKSTACK_TOKEN_SECRET}
```

### Reverse Proxy (nginx/traefik)

```nginx
location /mcp/ {
    proxy_pass http://localhost:8080/mcp/;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
}
```

## Benefits of Single Container

✅ **Simple deployment** - One container, not four  
✅ **Fast communication** - Services on localhost  
✅ **Easy management** - Start/stop everything together  
✅ **Resource efficient** - Shared base image  
✅ **Production ready** - Health checks included  

## Comparison with Separate Containers

**Single Container (This):**
- Simpler deployment
- Faster startup
- Better for small-medium scale
- Services are coupled

**Separate Containers:**
- Better scalability
- Can scale services independently
- More complex orchestration
- Better for large scale / Kubernetes

Choose based on your needs!
