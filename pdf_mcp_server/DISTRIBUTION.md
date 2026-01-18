# PDF MCP Server - Distribution Best Practices

## Overview

MCP servers follow a **lightweight, developer-friendly** distribution model. Unlike traditional software that needs `.msi` or `.deb` installers, MCP servers are distributed as **packages** that developers can easily install and integrate.

---

## ✅ Best Practices for MCP Server Distribution

### 1. **PyPI Package** (Recommended for Python MCP Servers)

This is the **standard** way to distribute Python-based MCP servers.

#### Installation for Users:
```bash
# Simple one-line install
pip install pdf-mcp-server

# Configure VS Code
pdf-mcp-server --configure-vscode

# Start server
pdf-mcp-server
```

#### Benefits:
- ✅ Cross-platform (Windows, Mac, Linux)
- ✅ Version management (`pip install --upgrade`)
- ✅ Dependency resolution automatic
- ✅ Familiar to developers
- ✅ No need for .msi or .deb

---

## 📦 How to Publish Your MCP Server

### Step 1: Prepare Package Structure

Your project now has the proper structure:

```
pdf_mcp_server/
├── src/
│   └── pdf_mcp_server/
│       ├── __init__.py
│       ├── app.py
│       ├── mcp_server.py
│       ├── mcp_client.py
│       └── mcp_config.json
├── tests/
│   ├── test_phase1.py
│   └── test_phase2b.py
├── setup.py
├── pyproject.toml
├── LICENSE
├── README.md
└── requirements.txt
```

### Step 2: Build the Package

```bash
# Install build tools
pip install build twine

# Build distribution files
python -m build

# This creates:
# - dist/pdf_mcp_server-0.2.0.tar.gz (source)
# - dist/pdf_mcp_server-0.2.0-py3-none-any.whl (wheel)
```

### Step 3: Test Locally

```bash
# Install your package locally
pip install -e .

# Test the commands
pdf-mcp-server --help
pdf-mcp

# Test import
python -c "from pdf_mcp_server import PDFMCPClient; print('OK')"
```

### Step 4: Publish to PyPI

```bash
# Create PyPI account at https://pypi.org/account/register/

# Upload to TestPyPI first (for testing)
twine upload --repository testpypi dist/*

# Test install from TestPyPI
pip install --index-url https://test.pypi.org/simple/ pdf-mcp-server

# If all works, upload to real PyPI
twine upload dist/*
```

### Step 5: Users Install

```bash
# Anyone in the world can now install with:
pip install pdf-mcp-server
```

---

## 🌐 Alternative Distribution Methods

### Option 1: GitHub Releases (Free)

**For users who want to install from source:**

```bash
pip install git+https://github.com/yourusername/pdf-mcp-server.git
```

**Benefits:**
- ✅ Free hosting
- ✅ No PyPI account needed
- ✅ Version tags

### Option 2: Docker Hub (Containerized)

```bash
# Pull and run
docker pull yourusername/pdf-mcp-server:latest
docker run -p 9001:9001 yourusername/pdf-mcp-server
```

**Benefits:**
- ✅ Isolated environment
- ✅ All dependencies included
- ✅ Platform-independent

### Option 3: NPM (if you port to Node.js)

```bash
npm install -g pdf-mcp-server
```

---

## 💰 Commercial Distribution Models

### Free/Open Source (Recommended for MCP Servers)
- **License:** MIT or Apache 2.0
- **Distribution:** PyPI + GitHub
- **Monetization:** 
  - Consulting services
  - Enterprise support
  - Premium features

### Freemium Model
- **Free tier:** Basic PDF processing
- **Paid tier:** Advanced features (OCR, batch processing, etc.)
- **Distribution:** PyPI (free) + Stripe/Gumroad (paid add-ons)

### Enterprise License
- **Distribution:** Private PyPI server or direct
- **Pricing:** Per-seat or per-server
- **Support:** SLA included

---

## 🔧 Configuration Best Practices

### Auto-Configuration Script

Create a simple setup command:

```python
# In your package
@click.command()
def configure_vscode():
    """Configure VS Code settings for PDF MCP Server"""
    settings_path = Path.home() / "AppData/Roaming/Code/User/settings.json"
    # ... add MCP server config
    print("✅ VS Code configured!")
```

Users run:
```bash
pdf-mcp-server --configure-vscode
```

---

## 📚 MCP Server Registry

Anthropic maintains an **MCP Server Registry** where you can list your server:

**Submit your server:**
https://github.com/anthropics/mcp-servers

**Requirements:**
- Open source (MIT/Apache license)
- Well-documented README
- Working examples
- Test coverage

**Benefits:**
- Discoverable by AI assistant users
- Official endorsement
- Community contributions

---

## 🎯 Why NOT .msi or .deb?

### MCP Servers Are Different:

1. **Developer Tools**: Used by developers, not end-users
2. **Lightweight**: No GUI, just background services
3. **Cross-Platform**: Python/Node.js run everywhere
4. **Easy Updates**: `pip install --upgrade` vs reinstalling .msi
5. **Virtual Environments**: Developers want isolation
6. **No Admin Rights**: pip doesn't require sudo/admin

### When You WOULD Need Installers:

- ❌ Enterprise deployment with Group Policy
- ❌ Non-technical end-users
- ❌ GUI applications
- ❌ System services/daemons

**For MCP servers? Package managers (pip/npm) are the standard. ✅**

---

## 📊 Comparison

| Method | Complexity | Reach | Updates | Best For |
|--------|------------|-------|---------|----------|
| **PyPI** | Low | High | Easy | Python MCP servers ✅ |
| **NPM** | Low | High | Easy | Node.js MCP servers |
| **GitHub** | Very Low | Medium | Manual | Open source |
| **Docker Hub** | Medium | High | Easy | Containerized |
| **.msi/.deb** | High | Medium | Hard | ❌ Not for MCP servers |

---

## 🚀 Quick Start for Distribution

```bash
# 1. Test locally
pip install -e .

# 2. Build package
python -m build

# 3. Upload to PyPI
twine upload dist/*

# 4. Users install
pip install pdf-mcp-server

# 5. Users run
pdf-mcp-server
```

---

## 📝 Example README for Users

````markdown
# PDF MCP Server

Process PDFs with AI assistants like GitHub Copilot.

## Installation

```bash
pip install pdf-mcp-server
```

## Quick Start

```bash
# Start server
pdf-mcp-server

# Configure VS Code (one-time)
# Add to settings.json:
{
  "github.copilot.advanced": {
    "mcp": {
      "servers": {
        "pdf": {"command": "pdf-mcp"}
      }
    }
  }
}
```

## Usage

Ask Copilot:
> Can you read this PDF? https://example.com/document.pdf

Done! ✅
````

---

## 🎓 Learning Resources

- **MCP Specification**: https://spec.modelcontextprotocol.io/
- **PyPI Publishing Guide**: https://packaging.python.org/tutorials/packaging-projects/
- **MCP Server Examples**: https://github.com/anthropics/mcp-servers

---

## ✅ Summary

**For MCP Servers:**
- ✅ Use PyPI (pip install)
- ✅ Use NPM (npm install) for Node.js
- ✅ Use Docker Hub for containers
- ❌ Don't use .msi or .deb

**Why?**
- MCP servers are developer tools
- Package managers are the standard
- Easy to install, update, and manage
- Cross-platform by default

---

**Version:** 0.2.0  
**Last Updated:** January 11, 2026
