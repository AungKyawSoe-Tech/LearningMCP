# Quick Publishing Guide

## Test the Package Locally

```bash
# Install in development mode
pip install -e .

# Test commands
pdf-mcp-server --help
pdf-mcp

# Test import
python -c "from pdf_mcp_server import PDFMCPClient; print('✅ Import successful')"
```

## Build the Package

```bash
# Install build tools
pip install build twine

# Build distribution
python -m build

# Output files:
# dist/pdf_mcp_server-0.2.0.tar.gz
# dist/pdf_mcp_server-0.2.0-py3-none-any.whl
```

## Publish to PyPI

### Step 1: Create PyPI Account
- Go to https://pypi.org/account/register/
- Verify email
- Enable 2FA

### Step 2: Create API Token
- Go to https://pypi.org/manage/account/token/
- Create token with scope: "Entire account"
- Save token (you'll only see it once)

### Step 3: Upload

```bash
# Upload to PyPI
twine upload dist/*

# Enter:
# Username: __token__
# Password: pypi-YOUR-API-TOKEN-HERE
```

### Step 4: Verify

```bash
# Install from PyPI
pip install pdf-mcp-server

# Test
pdf-mcp-server --help
```

## Update Version

```bash
# 1. Update version in:
#    - setup.py (version="0.2.1")
#    - pyproject.toml (version = "0.2.1")
#    - src/pdf_mcp_server/__init__.py (__version__ = "0.2.1")

# 2. Rebuild
rm -rf dist/
python -m build

# 3. Upload
twine upload dist/*

# 4. Users update
pip install --upgrade pdf-mcp-server
```

## Quick Commands

```bash
# Build
python -m build

# Upload
twine upload dist/*

# Test
pip install pdf-mcp-server

# Uninstall
pip uninstall pdf-mcp-server
```

Done! ✅
