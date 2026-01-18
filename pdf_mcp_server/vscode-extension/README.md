# PDF MCP VS Code Extension

A VS Code extension that integrates with the PDF MCP Server to process PDF files and extract text/images for AI analysis.

## Phase 2 - Extension Structure (Current)

This phase creates the basic VS Code extension structure with:
- Extension activation and commands
- Status bar indicator
- Server health check
- Configuration support

## Features (Phase 2)

- ✅ **Status Bar Indicator**: Shows if PDF MCP Server is running
- ✅ **Server Status Command**: Check and display server status
- ✅ **Configurable Endpoint**: Set custom server URL
- ⏳ **Process PDF from URL**: Coming in Phase 3
- ⏳ **Process PDF File**: Coming in Phase 3

## Installation & Testing (Phase 2)

1. **Install dependencies:**
   ```bash
   cd vscode-extension
   npm install
   ```

2. **Compile TypeScript:**
   ```bash
   npm run compile
   ```

3. **Test in VS Code:**
   - Open this folder in VS Code
   - Press F5 to launch Extension Development Host
   - Look for the status bar item on the right (shows PDF MCP status)
   - Open Command Palette (Ctrl+Shift+P) and search for "PDF MCP"

## Commands

- `PDF MCP: Check Server Status` - Display server status and version
- `PDF MCP: Process PDF from URL` - (Phase 3)
- `PDF MCP: Process PDF File` - (Phase 3)

## Configuration

Access via VS Code Settings (search for "PDF MCP"):

- `pdfmcp.serverEndpoint` - PDF MCP Server endpoint (default: http://localhost:9001)
- `pdfmcp.extractImages` - Extract images from PDFs (default: true)
- `pdfmcp.timeout` - Request timeout in seconds (default: 30)

## Testing Phase 2

1. Make sure the PDF MCP server is running:
   ```bash
   cd ../
   python app.py
   ```

2. In VS Code:
   - Press F5 to start debugging
   - Check the status bar (bottom right) - should show "✓ PDF MCP" (green) or "✗ PDF MCP" (red)
   - Click the status bar item to check server status
   - Use Command Palette: "PDF MCP: Check Server Status"

## Development

- `npm run compile` - Compile TypeScript
- `npm run watch` - Watch and recompile on changes
- `npm run lint` - Lint TypeScript code

## Next Steps

- **Phase 3**: Implement PDF processing commands (URL and file upload)
- **Phase 4**: Add flexible deployment configuration
