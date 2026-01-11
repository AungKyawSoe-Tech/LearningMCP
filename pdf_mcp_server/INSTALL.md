# PDF MCP Server - Installation Guide

## What You've Built

A **Model Context Protocol (MCP)** server that allows AI assistants like GitHub Copilot to process PDF files directly. When you paste a PDF URL, Copilot can automatically read and understand its contents.

## Quick Start

### 1. Start the PDF Processing Server (FastAPI)

This server does the actual PDF processing:

```powershell
cd pdf_mcp_server
python app.py
```

Server will run on `http://localhost:9001`

### 2. Test the MCP Protocol

```powershell
python test_phase2b.py
```

This tests the MCP JSON-RPC interface.

### 3. Configure VS Code to Use the MCP Server

Add to your VS Code `settings.json`:

**Windows:**
```json
{
  "github.copilot.advanced": {
    "mcp": {
      "servers": {
        "pdf-processor": {
          "command": "python",
          "args": [
            "c:\\CoPilot_Cli\\LearningMCP\\pdf_mcp_server\\mcp_server.py"
          ]
        }
      }
    }
  }
}
```

**Linux/Mac:**
```json
{
  "github.copilot.advanced": {
    "mcp": {
      "servers": {
        "pdf-processor": {
          "command": "python3",
          "args": [
            "/path/to/pdf_mcp_server/mcp_server.py"
          ]
        }
      }
    }
  }
}
```

### 4. Restart VS Code

After adding the configuration, restart VS Code for changes to take effect.

### 5. Test with Copilot

In VS Code, chat with Copilot:
```
Can you read this PDF and tell me the authors?
https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf
```

Copilot should be able to:
- Process the PDF automatically
- Extract the text
- Tell you the metadata (authors, title, etc.)

## How It Works

1. **FastAPI Server** (`app.py`) - Runs continuously, handles PDF processing
2. **MCP Server** (`mcp_server.py`) - Stdio-based JSON-RPC server that Copilot communicates with
3. **VS Code MCP Config** - Tells Copilot about your MCP server
4. **Copilot** - Automatically calls your server when it detects a PDF URL

## Architecture

```
User pastes PDF URL
    ↓
GitHub Copilot (detects URL)
    ↓
Calls MCP Server (mcp_server.py) via JSON-RPC
    ↓
MCP Server calls FastAPI Server (app.py)
    ↓
FastAPI processes PDF
    ↓
Returns text/images/metadata
    ↓
Copilot can now "read" the PDF
```

## Available Tools

Copilot can use these tools automatically:

1. **process_pdf_url** - Process a PDF from a URL
2. **process_pdf_file** - Process a local PDF file

## Troubleshooting

**Copilot can't access the server:**
- Make sure `app.py` is running on port 9001
- Check VS Code settings.json has correct paths
- Restart VS Code after config changes

**Python not found:**
- Use full path to Python in config: `"C:\\Python311\\python.exe"`
- Or use `python3` instead of `python`

**Permission errors:**
- Run VS Code as administrator (Windows)
- Check file permissions (Linux/Mac)

## Distribution

You can distribute this as:
- **Python Package** - `pip install your-pdf-mcp-server`
- **Docker Container** - Pre-configured and ready to run
- **Standalone Binary** - Using PyInstaller
- **Cloud Service** - Host and provide as SaaS

Users just need to:
1. Install/run your server
2. Add config to their VS Code settings
3. Copilot can now read PDFs!

## Next Steps

- Add authentication for cloud deployment
- Support more file types (Word, Excel, etc.)
- Add caching for frequently accessed PDFs
- Create installer/setup script
