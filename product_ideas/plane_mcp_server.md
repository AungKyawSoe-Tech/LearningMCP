# Plane MCP Server - Project Management for AI Agents

## Overview

**Purpose:** Enable AI agents to interact with Plane (open-source project management tool) for creating, reading, and managing issues, epics, sprints, and roadmaps.

**License:** AGPL-3.0 (Plane) + MIT (our MCP server code)
- **Important:** We use Plane via API only (no code modification)
- Our MCP server is separate MIT-licensed code
- No AGPL obligations since we don't modify Plane's source

**Use Case:** Part of the MCP Gateway ecosystem for AI agent team coordination.

---

## Why Plane?

**Advantages:**
- **Free for business use** (AGPL allows commercial use via API)
- **Modern UI** - Clean, Linear-like interface
- **Self-hosted** - Full data control, no vendor lock-in
- **Rich API** - RESTful API with comprehensive documentation
- **Active development** - Regular updates, growing community
- **Docker support** - Easy deployment
- **Features:**
  - Issues, Epics, Cycles (Sprints)
  - Roadmaps and project views
  - Team collaboration
  - Custom properties and states
  - Attachments and comments

**Alternatives Considered:**
- Jira (expensive, $7.75-15.25/user/month)
- Taiga (Django-based, good but less modern UI)
- OpenProject (enterprise-grade but heavier)

---

## Architecture

```
┌─────────────────────────────────────────────┐
│          HUMAN USERS                        │
│   ↓ Use Plane Web UI                       │
│   ↓ Create issues, manage sprints          │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│      Plane (Docker Container)               │
│      - Web UI (port 3000)                   │
│      - API (port 8000)                      │
│      - PostgreSQL database                  │
└─────────────────────────────────────────────┘
                    ↑
                    │ REST API calls
                    ↓
┌─────────────────────────────────────────────┐
│    Plane MCP Server (Our Code)              │
│    - plane_mcp_server/app.py (FastAPI)     │
│    - plane_mcp_server/mcp_server.py (MCP)  │
│    - plane_mcp_server/mcp_client.py        │
└─────────────────────────────────────────────┘
                    ↑
                    │ JSON-RPC over stdio
                    ↓
┌─────────────────────────────────────────────┐
│    MCP GATEWAY/ROUTER                       │
│    - Routes requests to correct MCP server  │
└─────────────────────────────────────────────┘
                    ↑
                    │
                    ↓
┌─────────────────────────────────────────────┐
│       AI ASSISTANT (Claude/Copilot)         │
└─────────────────────────────────────────────┘
```

---

## API Integration Plan

### Plane API Endpoints to Support

**Issues:**
- `GET /api/v1/workspaces/{workspace_slug}/projects/{project_id}/issues/` - List issues
- `POST /api/v1/workspaces/{workspace_slug}/projects/{project_id}/issues/` - Create issue
- `GET /api/v1/workspaces/{workspace_slug}/projects/{project_id}/issues/{issue_id}/` - Get issue details
- `PATCH /api/v1/workspaces/{workspace_slug}/projects/{project_id}/issues/{issue_id}/` - Update issue
- `DELETE /api/v1/workspaces/{workspace_slug}/projects/{project_id}/issues/{issue_id}/` - Delete issue

**Epics/Modules:**
- `GET /api/v1/workspaces/{workspace_slug}/projects/{project_id}/modules/` - List modules (epics)
- `POST /api/v1/workspaces/{workspace_slug}/projects/{project_id}/modules/` - Create module
- `GET /api/v1/workspaces/{workspace_slug}/projects/{project_id}/modules/{module_id}/issues/` - Get issues in module

**Cycles (Sprints):**
- `GET /api/v1/workspaces/{workspace_slug}/projects/{project_id}/cycles/` - List cycles
- `POST /api/v1/workspaces/{workspace_slug}/projects/{project_id}/cycles/` - Create cycle
- `GET /api/v1/workspaces/{workspace_slug}/projects/{project_id}/cycles/{cycle_id}/issues/` - Get issues in cycle

**Projects:**
- `GET /api/v1/workspaces/{workspace_slug}/projects/` - List projects
- `GET /api/v1/workspaces/{workspace_slug}/projects/{project_id}/` - Get project details

**Search:**
- `GET /api/v1/workspaces/{workspace_slug}/search/` - Global search

---

## MCP Tools to Implement

### Phase 1: Core Issue Management

1. **`list_issues`**
   - List issues with filters (assignee, status, priority, labels)
   - Returns: issue ID, title, description, status, assignee, priority

2. **`get_issue`**
   - Get detailed information about a specific issue
   - Returns: Full issue details including comments, attachments, history

3. **`create_issue`**
   - Create new issue with title, description, assignee, priority, labels
   - Returns: Created issue details with ID

4. **`update_issue`**
   - Update issue status, assignee, description, priority
   - Returns: Updated issue details

5. **`search_issues`**
   - Search issues by text query
   - Returns: Matching issues with relevance scores

### Phase 2: Epic/Module Management

6. **`list_modules`**
   - List all modules (epics) in a project
   - Returns: Module ID, name, description, progress

7. **`get_module_issues`**
   - Get all issues in a specific module/epic
   - Returns: List of issues with their relationships

8. **`create_module`**
   - Create new module/epic
   - Returns: Created module details

### Phase 3: Sprint/Cycle Management

9. **`list_cycles`**
   - List all cycles (sprints) in a project
   - Returns: Cycle ID, name, start/end dates, status

10. **`get_cycle_issues`**
    - Get all issues in a specific cycle/sprint
    - Returns: List of issues with sprint metadata

### Phase 4: Advanced Features

11. **`add_comment`**
    - Add comment to an issue
    - Returns: Comment ID and details

12. **`get_project_stats`**
    - Get project statistics (open/closed issues, velocity, etc.)
    - Returns: Statistics and charts data

---

## Roadmap

### 🎯 Phase 1: Setup & Authentication (Week 1)

**Tasks:**
1. ✅ Create `plane_mcp_server/` folder structure
2. ⏳ Set up Plane local instance with Docker
3. ⏳ Test Plane API authentication (API tokens)
4. ⏳ Create `app.py` with FastAPI basic structure
5. ⏳ Implement Plane API client wrapper
6. ⏳ Write authentication tests

**Deliverables:**
- Working Plane instance (Docker)
- API authentication working
- Basic FastAPI app structure

---

### 🎯 Phase 2: Core MCP Tools (Week 2)

**Tasks:**
1. ⏳ Implement `list_issues` endpoint
2. ⏳ Implement `get_issue` endpoint
3. ⏳ Implement `create_issue` endpoint
4. ⏳ Implement `update_issue` endpoint
5. ⏳ Implement `search_issues` endpoint
6. ⏳ Create MCP protocol handler (`mcp_server.py`)
7. ⏳ Write integration tests

**Deliverables:**
- 5 working MCP tools for issue management
- MCP protocol implementation
- Test suite

---

### 🎯 Phase 3: Epic/Module Support (Week 3)

**Tasks:**
1. ⏳ Implement `list_modules` endpoint
2. ⏳ Implement `get_module_issues` endpoint
3. ⏳ Implement `create_module` endpoint
4. ⏳ Add module filtering to issue queries
5. ⏳ Write tests for module operations

**Deliverables:**
- Module/epic management working
- Hierarchical issue tracking

---

### 🎯 Phase 4: Sprint/Cycle Support (Week 4)

**Tasks:**
1. ⏳ Implement `list_cycles` endpoint
2. ⏳ Implement `get_cycle_issues` endpoint
3. ⏳ Add cycle metadata to issue responses
4. ⏳ Implement sprint velocity calculations
5. ⏳ Write sprint-related tests

**Deliverables:**
- Sprint/cycle management working
- Velocity and burndown data available

---

### 🎯 Phase 5: Documentation & Distribution (Week 5)

**Tasks:**
1. ⏳ Write comprehensive API documentation
2. ⏳ Create usage examples and tutorials
3. ⏳ Package for PyPI distribution
4. ⏳ Create Docker image
5. ⏳ Write deployment guide (local, Docker, cloud)
6. ⏳ Create `PLANE_SETUP.md` with Plane installation guide

**Deliverables:**
- Complete documentation
- PyPI package
- Docker image
- Deployment guides

---

### 🎯 Phase 6: Integration with MCP Gateway (Week 6)

**Tasks:**
1. ⏳ Integrate with existing MCP Gateway/Router
2. ⏳ Test multi-MCP coordination (PDF + Plane)
3. ⏳ Implement cross-service workflows
   - Example: "Extract requirements from PDF and create issues in Plane"
4. ⏳ Add monitoring and logging
5. ⏳ Performance testing

**Deliverables:**
- Plane MCP integrated with gateway
- Cross-service workflows working
- Production-ready deployment

---

## Configuration

**Environment Variables:**
```bash
PLANE_API_URL=http://localhost:8000
PLANE_API_TOKEN=your_api_token_here
PLANE_WORKSPACE_SLUG=my-workspace
PLANE_PROJECT_ID=default-project
```

**config.json:**
```json
{
  "plane_mcp_endpoint": "http://localhost:9002",
  "plane_api": {
    "base_url": "http://localhost:8000",
    "workspace": "my-workspace",
    "default_project": "default-project"
  }
}
```

---

## Tech Stack

**Backend:**
- Python 3.11+
- FastAPI (REST API framework)
- httpx (async HTTP client for Plane API)
- pydantic (data validation)

**MCP Protocol:**
- JSON-RPC 2.0 over stdio
- Custom MCP server implementation

**Testing:**
- pytest (unit and integration tests)
- pytest-asyncio (async test support)
- Docker Compose (for local Plane instance)

**Distribution:**
- PyPI package
- Docker image
- pip installable

---

## Security Considerations

**API Tokens:**
- Store in environment variables or secure config
- Never commit to version control
- Support rotation

**Rate Limiting:**
- Respect Plane API rate limits
- Implement client-side throttling
- Cache frequently accessed data

**Data Privacy:**
- All data stays within your infrastructure
- No external API calls
- Audit logging for compliance

---

## Example Usage

### Via MCP Protocol (AI Agent)

```json
{
  "jsonrpc": "2.0",
  "method": "tools/call",
  "params": {
    "name": "create_issue",
    "arguments": {
      "title": "Implement PDF batch processing",
      "description": "Add batch processing support to PDF MCP server",
      "priority": "high",
      "assignee": "john@example.com",
      "labels": ["enhancement", "pdf-server"]
    }
  },
  "id": 1
}
```

### Via Python Client

```python
from plane_mcp_client import PlaneMCPClient

client = PlaneMCPClient(
    base_url="http://localhost:9002",
    api_token="your_token"
)

# Create issue
issue = client.create_issue(
    title="Implement OCR support",
    description="Add Tesseract OCR for scanned PDFs",
    priority="high"
)

# List issues
issues = client.list_issues(status="open", assignee="me")

# Search
results = client.search_issues("PDF processing")
```

---

## Integration with PDF MCP Server

**Example Workflow:**

1. AI agent receives task: "Analyze requirements document and create tasks"
2. **MCP Gateway** routes to **PDF MCP Server**:
   - Extract text from requirements.pdf
   - Parse sections and requirements
3. **MCP Gateway** routes to **Plane MCP Server**:
   - Create epic "Requirements Implementation"
   - For each requirement, create issue
   - Link issues to epic
   - Assign to appropriate team members
4. **Result:** Automated project setup from PDF document

---

## Next Steps After Plane MCP

**BookStack MCP Server:**
- Documentation and wiki management
- Store architectural decisions, API docs, runbooks

**GitHub MCP Server:**
- Pull request management
- Code review coordination
- Repository insights

**MCP Gateway Enhancement:**
- Multi-MCP orchestration
- Complex workflow support
- Agent skill routing

---

## Resources

**Plane Documentation:**
- [Plane Official Docs](https://docs.plane.so/)
- [Plane API Documentation](https://docs.plane.so/api-reference)
- [Plane GitHub Repository](https://github.com/makeplane/plane)
- [Plane Docker Setup](https://docs.plane.so/self-hosting/docker-compose)

**Similar Projects:**
- Jira REST API documentation
- GitHub Issues API
- Linear API (for inspiration)

---

**Status:** 📋 Planning Phase

**Last Updated:** January 12, 2026

**Dependencies:**
- PDF MCP Server (completed) ✅
- MCP Gateway/Router (in progress) ⏳
- Plane instance setup (pending) ⏳
