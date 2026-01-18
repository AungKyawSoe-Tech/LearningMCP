# BookStack MCP Server

FastAPI-based MCP server for BookStack documentation platform integration.

## Prerequisites

**You need access to a BookStack instance:**
- ✅ **Existing BookStack installation** (your company/team's wiki)
- ✅ **Cloud-hosted BookStack** (various hosting providers)
- ✅ **Local Docker** (for testing - see docker-compose.yml)

**You do NOT need BookStack installed locally** - this MCP server just needs API access to any BookStack instance.

## Features

- ✅ Create, read, update, delete pages
- ✅ Search pages
- ✅ Manage books and chapters
- ✅ Export pages (PDF, Markdown)
- ✅ Full BookStack API integration

## Quick Start

### 1. Configure Environment

```bash
cp .env.example .env
# Edit .env with your BookStack API credentials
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
python -m src.bookstack_mcp_server.app
```

Server runs on: http://localhost:9003

### 3. Test Endpoints

```powershell
# Health check
curl http://localhost:9003/

# Create page
curl -X POST http://localhost:9003/pages/create `
  -H "Content-Type: application/json" `
  -d '{
    "book_id": 1,
    "name": "New Page",
    "markdown": "# Hello World\nThis is a test page."
  }'

# Search pages
curl -X POST http://localhost:9003/pages/search `
  -H "Content-Type: application/json" `
  -d '{"search": "API documentation"}'
```

## API Endpoints

### Pages
- `POST /pages/create` - Create new page
- `POST /pages/get` - Get page by ID
- `POST /pages/update` - Update page
- `POST /pages/search` - Search pages
- `DELETE /pages/delete/{page_id}` - Delete page

### Books
- `POST /books/create` - Create new book
- `GET /books/list` - List all books
- `GET /books/get/{book_id}` - Get book details

### Chapters
- `POST /chapters/create` - Create new chapter

### Export
- `GET /export/page/{page_id}/pdf` - Export page as PDF
- `GET /export/page/{page_id}/markdown` - Export page as Markdown

## Configuration

Environment variables in `.env`:

```env
BOOKSTACK_URL=http://localhost:6875
BOOKSTACK_TOKEN_ID=your_token_id
BOOKSTACK_TOKEN_SECRET=your_token_secret
PORT=9003
```

## Integration with Gateway

The MCP Gateway routes requests to this server:

```
Gateway: POST /mcp/bookstack/pages/create
  → BookStack MCP: POST /pages/create
```

See [roadmap](../product_ideas/bookstack_mcp_server.md) for implementation details.
