# Plane MCP Server

FastAPI-based MCP server for Plane project management platform integration.

## Prerequisites

**You need access to a Plane instance:**
- ✅ **Existing Plane installation** (your company/team's instance)
- ✅ **Plane Cloud** (https://plane.so - hosted service)
- ✅ **Local Docker** (for testing - see docker-compose.yml)

**You do NOT need Plane installed locally** - this MCP server just needs API access to any Plane instance.

## Features

- ✅ List issues with filtering (state, priority, assignee)
- ✅ Create new issues
- ✅ Update existing issues
- ✅ Get issue details
- ✅ Add comments to issues
- ✅ List projects

## Quick Start

### 1. Configure Environment

```bash
cp .env.example .env
# Edit .env with your Plane API credentials
```

### 2. Start Server

```powershell
.\start_server.ps1
```

Or manually:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.plane_mcp_server.app
```

Server runs on: http://localhost:9002

### 3. Test Endpoints

```powershell
# Health check
curl http://localhost:9002/

# List issues
curl -X POST http://localhost:9002/issues/list `
  -H "Content-Type: application/json" `
  -d '{"project_id": "your-project-id"}'

# Create issue
curl -X POST http://localhost:9002/issues/create `
  -H "Content-Type: application/json" `
  -d '{
    "project_id": "your-project-id",
    "name": "New Issue",
    "description": "Issue description",
    "priority": "high"
  }'
```

## API Endpoints

### Core Operations
- `POST /issues/list` - List issues with filtering
- `POST /issues/create` - Create new issue
- `POST /issues/update` - Update issue
- `GET /issues/get/{issue_id}` - Get issue details
- `POST /issues/comment` - Add comment to issue
- `GET /projects/list` - List all projects

## Configuration

Environment variables in `.env`:

```env
PLANE_API_URL=http://localhost:3000/api
PLANE_API_KEY=your_plane_api_key
PORT=9002
```

## Integration with Gateway

The MCP Gateway routes requests to this server:

```
Gateway: POST /mcp/plane/issues/list
  → Plane MCP: POST /issues/list
```

See [roadmap](../product_ideas/plane_mcp_server.md) for implementation details.
