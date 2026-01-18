# PDF MCP Server - Project Summary

## What This Does

**Automatically converts PDF files to Markdown** when you ask GitHub Copilot to read them. The Markdown filename is based on the PDF's title.

### Example

```
You: Can you read this PDF?
     https://example.com/C++_Refresher_Course.pdf

Copilot: ✅ PDF processed and saved as Markdown
         **Saved as:** C++ Refresher Course.md
         **Pages:** 1037
```

## Key Features

✅ **Automatic Markdown Conversion** - No user interaction needed  
✅ **Smart Filename** - Uses PDF title from metadata  
✅ **GitHub Copilot Integration** - Works via Model Context Protocol  
✅ **Fast Processing** - Efficient text extraction  
✅ **Clean Output** - Markdown format perfect for AI consumption  

## Production-Ready Files

### Core Files
- **`mcp_server.py`** - MCP protocol handler (JSON-RPC over stdio)
- **`mcp_client.py`** - Python client library for programmatic access
- **`app.py`** - FastAPI backend server (REST API on port 9001)
- **`requirements.txt`** - Python dependencies

### Configuration
- **`mcp_config.json`** - MCP server configuration
- **`add_vscode_config.ps1`** - Auto-configure VS Code settings

### Deployment
- **`Dockerfile`** - Docker containerization
- **`start_server.ps1`** / **`start_server.sh`** - Server startup scripts

### Testing
- **`test_phase1.py`** - Client library tests
- **`test_phase2b.py`** - MCP protocol tests
- **`test_server.py`** - Server health checks

### Documentation
- **`README.md`** - Complete usage guide
- **`INSTALL.md`** - Installation instructions
- **`.gitignore`** - Git exclusions (venv, __pycache__, generated .md files)

## Files Excluded from Git

The `.gitignore` prevents these from being committed:
- `venv/` - Virtual environment
- `__pycache__/` - Python cache
- `*.md` - Generated Markdown files (except README.md, INSTALL.md)
- Test outputs and temporary files

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      GitHub Copilot (VS Code)                   │
└────────────────────────────┬────────────────────────────────────┘
                             │ (stdio: JSON-RPC 2.0)
                             ↓
                    ┌────────────────────┐
                    │   mcp_server.py    │ ← MCP Protocol Layer
                    │  (stdio handler)   │
                    └─────────┬──────────┘
                              │
                              ↓
                    ┌────────────────────┐
                    │   mcp_client.py    │ ← Python Client Library
                    └─────────┬──────────┘
                              │ (HTTP)
                              ↓
                    ┌────────────────────┐
                    │      app.py        │ ← FastAPI REST Server
                    │  (localhost:9001)  │
                    └─────────┬──────────┘
                              │
                              ↓
                    ┌────────────────────┐
                    │     pdfplumber     │ ← PDF Processing Engine
                    └────────────────────┘
                              │
                              ↓
                    ┌────────────────────┐
                    │   Markdown File    │ ← Auto-saved Output
                    │   (Title-based)    │
                    └────────────────────┘
```

## How It Works

1. **User asks Copilot** to read a PDF (URL or file upload)
2. **Copilot calls MCP server** via JSON-RPC over stdio
3. **MCP server delegates** to FastAPI backend (HTTP)
4. **FastAPI extracts** PDF content using pdfplumber
5. **Auto-saves as Markdown** with title-based filename
6. **Returns confirmation** to Copilot with preview

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Configure VS Code
.\add_vscode_config.ps1

# Start backend server (keep running)
python app.py
```

## Testing Before Git Commit

```bash
# Test client library
python test_phase1.py

# Test MCP protocol
python test_phase2b.py

# All tests should pass ✅
```

## Git Commit Checklist

- [x] Remove test/demo files
- [x] Create .gitignore
- [x] Update README with new behavior
- [x] Verify auto-save functionality works
- [x] All core files present
- [x] Tests pass
- [x] Documentation complete

## Ready for GitHub! 🚀

The project is clean and production-ready. All temporary files removed, .gitignore configured, and documentation updated.

---

**Version:** 0.2.0 (Auto-Save)  
**Last Updated:** January 11, 2026
