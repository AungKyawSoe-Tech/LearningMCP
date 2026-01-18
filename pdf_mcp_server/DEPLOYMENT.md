# PDF MCP Server - Deployment Guide

## Distribution & Deployment Options

This guide explains how to deploy the PDF MCP Server on another PC for different use cases.

---

## Option 1: Local Installation (Same as Development)

**Use Case:** Each user runs their own MCP server on their laptop

### Steps:

1. **Clone/Copy the repository**
   ```bash
   git clone <your-repo-url>
   cd pdf_mcp_server
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure VS Code**
   ```powershell
   .\add_vscode_config.ps1
   ```

4. **Start the FastAPI backend** (keep running)
   ```bash
   python app.py
   ```

5. **GitHub Copilot will use the MCP server automatically**

**Pros:**
- ✅ No network setup needed
- ✅ Fast (localhost)
- ✅ Privacy (all processing local)

**Cons:**
- ❌ Each user needs to install
- ❌ Each user needs Python environment

---

## Option 2: Centralized Server (Network Deployment)

**Use Case:** One server, multiple users connect to it

### Architecture:
```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   User 1    │      │   User 2    │      │   User 3    │
│  (Copilot)  │      │  (Copilot)  │      │  (Copilot)  │
└──────┬──────┘      └──────┬──────┘      └──────┬──────┘
       │                    │                    │
       └────────────────────┼────────────────────┘
                            │ HTTP (port 9001)
                            ↓
                   ┌─────────────────┐
                   │  Central Server │
                   │   FastAPI       │
                   │  (app.py)       │
                   └─────────────────┘
```

### Server Setup:

1. **On the central server (Windows/Linux):**
   ```bash
   # Install dependencies
   pip install -r requirements.txt
   
   # Start server (accessible from network)
   python app.py --host 0.0.0.0 --port 9001
   ```

2. **Modify app.py to allow network access:**
   ```python
   if __name__ == "__main__":
       import uvicorn
       uvicorn.run(app, host="0.0.0.0", port=9001)
   ```

3. **Configure firewall:**
   - Open port 9001
   - Allow incoming connections

### Client Setup (Each User):

1. **Update MCP client endpoint:**
   Edit `mcp_config.json`:
   ```json
   {
     "pdf_mcp_endpoint": "http://server-ip:9001"
   }
   ```

2. **Update VS Code settings.json:**
   ```json
   {
     "github.copilot.advanced": {
       "mcp": {
         "servers": {
           "pdf-mcp-server": {
             "command": "python",
             "args": ["path/to/mcp_server.py"],
             "env": {
               "PDF_SERVER_URL": "http://server-ip:9001"
             }
           }
         }
       }
     }
   }
   ```

**Pros:**
- ✅ Install once, use from multiple PCs
- ✅ Centralized management
- ✅ No local Python needed on client machines

**Cons:**
- ❌ Network latency
- ❌ Single point of failure
- ❌ Security considerations (expose port)

---

## Option 3: Docker Container (Recommended for Production)

**Use Case:** Easy deployment, portable, scalable

### Build Docker Image:

```bash
docker build -t pdf-mcp-server:latest .
```

### Run on Server:

```bash
# Run container
docker run -d \
  --name pdf-mcp-server \
  -p 9001:9001 \
  --restart unless-stopped \
  pdf-mcp-server:latest

# Check logs
docker logs -f pdf-mcp-server
```

### Run with Docker Compose:

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  pdf-mcp-server:
    build: .
    ports:
      - "9001:9001"
    restart: unless-stopped
    environment:
      - LOG_LEVEL=info
```

Then:
```bash
docker-compose up -d
```

**Pros:**
- ✅ Isolated environment
- ✅ Easy to update/rollback
- ✅ Portable across platforms
- ✅ Production-ready

**Cons:**
- ❌ Requires Docker knowledge
- ❌ Slight overhead

---

## Option 4: Cloud Deployment (Azure/AWS/GCP)

**Use Case:** Remote team, high availability, scalability

### Deploy to Azure Container Instances:

```bash
# Login to Azure
az login

# Create resource group
az group create --name pdf-mcp-rg --location eastus

# Deploy container
az container create \
  --resource-group pdf-mcp-rg \
  --name pdf-mcp-server \
  --image <your-docker-image> \
  --cpu 2 --memory 4 \
  --ports 9001 \
  --dns-name-label pdf-mcp-unique \
  --restart-policy Always
```

Access at: `http://pdf-mcp-unique.eastus.azurecontainer.io:9001`

### Deploy to AWS (ECS/Fargate):

1. Push image to ECR
2. Create ECS task definition
3. Create Fargate service
4. Configure load balancer

**Pros:**
- ✅ High availability
- ✅ Auto-scaling
- ✅ Global access
- ✅ Managed infrastructure

**Cons:**
- ❌ Cost (monthly fees)
- ❌ Complex setup
- ❌ Security setup needed

---

## Option 5: Executable Package (PyInstaller)

**Use Case:** Distribute as standalone .exe (no Python needed)

### Build Executable:

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile \
  --add-data "requirements.txt;." \
  --hidden-import pdfplumber \
  --hidden-import fastapi \
  app.py

# Output: dist/app.exe
```

### Distribute:
- Zip the `dist` folder
- Users just run `app.exe`
- No Python installation needed

**Pros:**
- ✅ No Python needed on target PC
- ✅ Double-click to run
- ✅ Simple for non-technical users

**Cons:**
- ❌ Large file size (50-100MB)
- ❌ Windows-only (need separate build for Linux/Mac)

---

## Recommended Deployment Strategy

### For Small Teams (< 10 users):
**Option 1 (Local)** or **Option 3 (Docker on shared server)**

### For Medium Teams (10-50 users):
**Option 3 (Docker)** + **Option 2 (Centralized)**

### For Large Organizations (50+ users):
**Option 4 (Cloud)** with load balancing

### For External Distribution:
**Option 5 (Executable)** for simplicity

---

## Security Considerations

### Network Deployment:
1. **Use HTTPS** (add SSL certificate)
2. **Add authentication** (API keys, OAuth)
3. **Rate limiting** (prevent abuse)
4. **Firewall rules** (restrict to VPN/internal network)

### Update app.py for authentication:
```python
from fastapi import FastAPI, Depends, HTTPException, Header

async def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != "your-secret-key":
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key

@app.post("/pdf/url", dependencies=[Depends(verify_api_key)])
async def process_pdf_url(...):
    # ... existing code
```

---

## Quick Start Commands

### Local Development:
```bash
python app.py
```

### Docker:
```bash
docker-compose up -d
```

### Check Status:
```bash
curl http://localhost:9001/
```

### View Logs:
```bash
# Local
python app.py  # see console output

# Docker
docker logs -f pdf-mcp-server
```

---

## Support & Troubleshooting

### Common Issues:

**Port 9001 already in use:**
```bash
# Windows
netstat -ano | findstr :9001
taskkill /PID <process-id> /F

# Linux
lsof -i :9001
kill -9 <PID>
```

**Cannot connect from another PC:**
- Check firewall settings
- Verify server IP address
- Ensure app.py uses `host="0.0.0.0"`

**Timeout errors:**
- Increase timeout in `mcp_server.py` (currently 300s)
- Check network bandwidth for large PDFs

---

**Version:** 0.2.0  
**Last Updated:** January 11, 2026
