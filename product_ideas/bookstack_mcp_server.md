# BookStack MCP Server - Documentation & Knowledge Base for AI Agents

## Overview

**Purpose:** Enable AI agents to interact with BookStack (open-source documentation platform) for creating, reading, and managing documentation, wikis, and knowledge bases.

**License:** MIT (BookStack) + MIT (our MCP server code)
- **Fully permissive** for commercial use
- No restrictions on modifications or redistribution
- Perfect for building proprietary integrations

**Use Case:** Part of the MCP Gateway ecosystem for AI agent team documentation and knowledge management.

---

## Why BookStack?

**Advantages:**
- **MIT License** - Most permissive, zero licensing concerns
- **Beautiful UI** - Book-like structure (Books → Chapters → Pages)
- **Self-hosted** - Complete data ownership
- **Excellent API** - RESTful API with good documentation
- **Mature & Stable** - Active since 2015, well-maintained
- **Markdown + WYSIWYG** - Flexible content editing
- **Features:**
  - Hierarchical organization (Books/Chapters/Pages)
  - Rich text editor with Markdown support
  - Code highlighting and diagrams
  - Image galleries and attachments
  - Search and tagging
  - Version history
  - Fine-grained permissions

**Alternatives Considered:**
- Confluence (expensive, $5.75-11/user/month)
- Wiki.js (AGPL-3.0, modern but more complex)
- DokuWiki (GPL-2.0, file-based, simpler but less features)
- Outline (AGPL-3.0, real-time collaboration focus)

---

## Architecture

```
┌─────────────────────────────────────────────┐
│          HUMAN USERS                        │
│   ↓ Use BookStack Web UI                   │
│   ↓ Write docs, create pages               │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│      BookStack (Docker Container)           │
│      - Web UI (port 6875)                   │
│      - API (/api/)                          │
│      - MySQL database                       │
└─────────────────────────────────────────────┘
                    ↑
                    │ REST API calls
                    ↓
┌─────────────────────────────────────────────┐
│    BookStack MCP Server (Our Code)          │
│    - bookstack_mcp_server/app.py (FastAPI) │
│    - bookstack_mcp_server/mcp_server.py    │
│    - bookstack_mcp_server/mcp_client.py    │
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

### BookStack API Endpoints to Support

**Books:**
- `GET /api/books` - List all books
- `POST /api/books` - Create book
- `GET /api/books/{id}` - Get book details
- `PUT /api/books/{id}` - Update book
- `DELETE /api/books/{id}` - Delete book

**Chapters:**
- `GET /api/chapters` - List all chapters
- `POST /api/chapters` - Create chapter
- `GET /api/chapters/{id}` - Get chapter details
- `PUT /api/chapters/{id}` - Update chapter
- `DELETE /api/chapters/{id}` - Delete chapter

**Pages:**
- `GET /api/pages` - List all pages
- `POST /api/pages` - Create page
- `GET /api/pages/{id}` - Get page details
- `PUT /api/pages/{id}` - Update page content
- `DELETE /api/pages/{id}` - Delete page
- `GET /api/pages/{id}/export/html` - Export page as HTML
- `GET /api/pages/{id}/export/pdf` - Export page as PDF
- `GET /api/pages/{id}/export/markdown` - Export page as Markdown

**Search:**
- `GET /api/search?query={text}` - Search across all content
- `GET /api/search?query={text}&page=1&count=20` - Paginated search

**Attachments:**
- `GET /api/attachments` - List attachments
- `POST /api/attachments` - Upload attachment
- `GET /api/attachments/{id}` - Get attachment details
- `DELETE /api/attachments/{id}` - Delete attachment

**Shelves:**
- `GET /api/shelves` - List all shelves (book collections)
- `POST /api/shelves` - Create shelf
- `GET /api/shelves/{id}` - Get shelf details

---

## MCP Tools to Implement

### Phase 1: Core Page Management

1. **`create_page`**
   - Create documentation page with title and content (Markdown or HTML)
   - Parameters: title, content, book_id, chapter_id (optional)
   - Returns: Created page with ID and URL

2. **`get_page`**
   - Retrieve page content by ID or slug
   - Returns: Full page content with metadata

3. **`update_page`**
   - Update existing page content
   - Returns: Updated page details

4. **`search_docs`**
   - Search documentation by text query
   - Returns: Matching pages with snippets and relevance scores

5. **`list_pages`**
   - List pages with filters (book, chapter, tags)
   - Returns: Page list with summaries

### Phase 2: Book & Chapter Management

6. **`create_book`**
   - Create new documentation book (top-level container)
   - Returns: Created book with ID

7. **`create_chapter`**
   - Create chapter within a book
   - Returns: Created chapter details

8. **`get_book_structure`**
   - Get hierarchical structure of book (chapters and pages)
   - Returns: Tree structure with all content

9. **`list_books`**
   - List all books
   - Returns: Books with descriptions and page counts

### Phase 3: Export & Import

10. **`export_page`**
    - Export page in various formats (HTML, PDF, Markdown)
    - Returns: Exported content or file path

11. **`export_book`**
    - Export entire book as single document
    - Returns: Combined export of all chapters and pages

12. **`import_markdown`**
    - Create pages from Markdown content
    - Returns: Created page IDs

### Phase 4: Advanced Features

13. **`add_attachment`**
    - Upload file attachment to page
    - Returns: Attachment ID and URL

14. **`get_page_history`**
    - Get revision history of a page
    - Returns: List of revisions with timestamps and authors

15. **`create_shelf`**
    - Create shelf (collection of books)
    - Returns: Created shelf details

---

## Roadmap

### 🎯 Phase 1: Setup & Authentication (Week 1)

**Tasks:**
1. ✅ Create `bookstack_mcp_server/` folder structure
2. ⏳ Set up BookStack local instance with Docker
3. ⏳ Generate API token and test authentication
4. ⏳ Create `app.py` with FastAPI basic structure
5. ⏳ Implement BookStack API client wrapper
6. ⏳ Write authentication tests

**Deliverables:**
- Working BookStack instance (Docker)
- API authentication working
- Basic FastAPI app structure

---

### 🎯 Phase 2: Core MCP Tools (Week 2)

**Tasks:**
1. ⏳ Implement `create_page` endpoint
2. ⏳ Implement `get_page` endpoint
3. ⏳ Implement `update_page` endpoint
4. ⏳ Implement `search_docs` endpoint
5. ⏳ Implement `list_pages` endpoint
6. ⏳ Create MCP protocol handler (`mcp_server.py`)
7. ⏳ Write integration tests

**Deliverables:**
- 5 working MCP tools for page management
- MCP protocol implementation
- Test suite

---

### 🎯 Phase 3: Book & Chapter Support (Week 3)

**Tasks:**
1. ⏳ Implement `create_book` endpoint
2. ⏳ Implement `create_chapter` endpoint
3. ⏳ Implement `get_book_structure` endpoint
4. ⏳ Implement `list_books` endpoint
5. ⏳ Add hierarchical navigation support
6. ⏳ Write tests for book/chapter operations

**Deliverables:**
- Book and chapter management working
- Hierarchical documentation structure

---

### 🎯 Phase 4: Export & Import (Week 4)

**Tasks:**
1. ⏳ Implement `export_page` (HTML, PDF, Markdown)
2. ⏳ Implement `export_book` (full book export)
3. ⏳ Implement `import_markdown` (bulk import)
4. ⏳ Add format conversion helpers
5. ⏳ Write export/import tests

**Deliverables:**
- Multi-format export working
- Markdown import for automation
- Format conversion utilities

---

### 🎯 Phase 5: Documentation & Distribution (Week 5)

**Tasks:**
1. ⏳ Write comprehensive API documentation
2. ⏳ Create usage examples and tutorials
3. ⏳ Package for PyPI distribution
4. ⏳ Create Docker image
5. ⏳ Write deployment guide (local, Docker, cloud)
6. ⏳ Create `BOOKSTACK_SETUP.md` with installation guide

**Deliverables:**
- Complete documentation
- PyPI package
- Docker image
- Deployment guides

---

### 🎯 Phase 6: Integration with MCP Gateway (Week 6)

**Tasks:**
1. ⏳ Integrate with existing MCP Gateway/Router
2. ⏳ Test multi-MCP coordination (PDF + Plane + BookStack)
3. ⏳ Implement cross-service workflows
   - Example: "Extract text from PDF, create tasks in Plane, document in BookStack"
4. ⏳ Add monitoring and logging
5. ⏳ Performance testing

**Deliverables:**
- BookStack MCP integrated with gateway
- Complete 3-way MCP coordination working
- Production-ready deployment

---

## Configuration

**Environment Variables:**
```bash
BOOKSTACK_BASE_URL=http://localhost:6875
BOOKSTACK_API_TOKEN_ID=your_token_id_here
BOOKSTACK_API_TOKEN_SECRET=your_token_secret_here
```

**config.json:**
```json
{
  "bookstack_mcp_endpoint": "http://localhost:9003",
  "bookstack_api": {
    "base_url": "http://localhost:6875",
    "timeout": 30
  }
}
```

---

## Tech Stack

**Backend:**
- Python 3.11+
- FastAPI (REST API framework)
- httpx (async HTTP client for BookStack API)
- pydantic (data validation)
- markdown (Markdown processing)

**MCP Protocol:**
- JSON-RPC 2.0 over stdio
- Custom MCP server implementation

**Testing:**
- pytest (unit and integration tests)
- pytest-asyncio (async test support)
- Docker Compose (for local BookStack instance)

**Distribution:**
- PyPI package
- Docker image
- pip installable

---

## Security Considerations

**API Tokens:**
- BookStack uses token ID + token secret pair
- Store in environment variables or secure config
- Never commit to version control
- Support token rotation

**Rate Limiting:**
- Implement client-side throttling
- Cache frequently accessed pages
- Respect server limits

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
    "name": "create_page",
    "arguments": {
      "title": "PDF MCP Server Architecture",
      "content": "# Architecture\n\n## Overview\nThe PDF MCP Server provides...",
      "book_id": 1,
      "chapter_id": 3,
      "tags": ["architecture", "pdf-server"]
    }
  },
  "id": 1
}
```

### Via Python Client

```python
from bookstack_mcp_client import BookStackMCPClient

client = BookStackMCPClient(
    base_url="http://localhost:9003",
    api_token_id="your_token_id",
    api_token_secret="your_secret"
)

# Create book
book = client.create_book(
    name="MCP Server Documentation",
    description="Complete guide for MCP server ecosystem"
)

# Create page
page = client.create_page(
    title="Getting Started",
    content="# Getting Started\n\nWelcome to...",
    book_id=book["id"]
)

# Search documentation
results = client.search_docs("PDF processing")

# Export page as Markdown
markdown = client.export_page(page["id"], format="markdown")
```

---

## Integration Examples

### Example 1: Document API from Code

**Workflow:**
1. AI agent analyzes Python code
2. Extracts docstrings and function signatures
3. Creates BookStack pages for each module
4. Generates API documentation automatically

```python
# AI agent uses BookStack MCP to document code
page = bookstack_client.create_page(
    title="PDF MCP Server API Reference",
    content=generated_api_docs,
    book_id=api_docs_book,
    tags=["api", "reference", "auto-generated"]
)
```

### Example 2: Requirements to Documentation

**Workflow:**
1. PDF MCP extracts requirements from PDF
2. Plane MCP creates issues for each requirement
3. BookStack MCP creates requirement specification pages
4. Links pages to Plane issues for traceability

### Example 3: Meeting Notes Automation

**Workflow:**
1. AI agent receives meeting transcript
2. Extracts action items → Creates Plane issues
3. Extracts decisions → Creates BookStack decision log page
4. Tags and categorizes automatically

---

## BookStack Data Model

```
Shelves (Collections)
  └── Books
       └── Chapters
            └── Pages
                 ├── Content (HTML/Markdown)
                 ├── Attachments
                 ├── Tags
                 └── Revisions
```

**Hierarchical Organization:**
- **Shelf**: Collection of related books (e.g., "Product Documentation")
- **Book**: Top-level documentation unit (e.g., "MCP Gateway Guide")
- **Chapter**: Section within a book (e.g., "Installation")
- **Page**: Individual documentation page (e.g., "Docker Setup")

---

## Advanced Features to Consider

**Version Control Integration:**
- Sync BookStack pages with Git repository
- Track changes in external version control
- Automated commits on page updates

**Template System:**
- Create page templates for consistency
- Auto-populate new pages from templates
- Standardize documentation structure

**Automated Documentation:**
- Generate docs from code comments
- Extract API specs from OpenAPI/Swagger
- Create architecture diagrams from code

**Cross-Linking:**
- Automatic linking between BookStack pages and Plane issues
- Reference tracking across documentation
- Bidirectional synchronization

---

## Performance Considerations

**Caching:**
- Cache frequently accessed pages
- Invalidate cache on updates
- Use Redis for distributed caching

**Batch Operations:**
- Bulk page creation from templates
- Batch export for offline access
- Parallel API calls for performance

**Search Optimization:**
- Index frequently searched content
- Use BookStack's built-in search
- Consider Elasticsearch for large deployments

---

## Next Steps After BookStack MCP

**GitHub MCP Server:**
- Pull request documentation
- Code review workflows
- Repository README management

**Complete MCP Ecosystem:**
- PDF MCP ✅
- Plane MCP (in progress)
- BookStack MCP (in progress)
- GitHub MCP (planned)
- MCP Gateway/Router (orchestration)

**AI Agent Workflows:**
- Automated documentation generation
- Cross-platform project management
- Intelligent knowledge base building

---

## Resources

**BookStack Documentation:**
- [BookStack Official Site](https://www.bookstackapp.com/)
- [BookStack API Documentation](https://www.bookstackapp.com/docs/api/)
- [BookStack GitHub Repository](https://github.com/BookStackApp/BookStack)
- [BookStack Docker Setup](https://www.bookstackapp.com/docs/admin/installation/#docker)

**Similar Projects:**
- Confluence REST API documentation
- Notion API (for inspiration)
- GitBook API
- Wiki.js API

**Community:**
- [BookStack Discord](https://discord.gg/ztkBqR2)
- [BookStack GitHub Discussions](https://github.com/BookStackApp/BookStack/discussions)

---

**Status:** 📋 Planning Phase

**Last Updated:** January 12, 2026

**Dependencies:**
- PDF MCP Server (completed) ✅
- Plane MCP Server (in progress) ⏳
- MCP Gateway/Router (in progress) ⏳
- BookStack instance setup (pending) ⏳

---

## MIT License Benefits

**Why MIT Matters for This Project:**

✅ **Commercial Use** - Build paid products without restrictions
✅ **Modification** - Customize BookStack if needed
✅ **Distribution** - Resell or bundle with your product
✅ **Private Use** - Use internally without disclosure
✅ **Patent Grant** - Protection from patent claims
❌ **No Copyleft** - No obligation to open-source your code

**This makes BookStack perfect for:**
- SaaS products
- Enterprise deployments
- Proprietary integrations
- Commercial MCP gateway services
