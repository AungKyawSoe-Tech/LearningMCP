# PDF MCP Server

A Model Context Protocol (MCP) server that processes PDF files and automatically saves them as Markdown, making PDF content accessible to AI agents like GitHub Copilot.

## Features

- **Automatic Markdown Conversion**: PDFs are automatically saved as Markdown files
- **Smart Filename Generation**: Uses PDF title from metadata (e.g., "C++ Refresher Course.pdf" → "C++ Refresher Course.md")
- **OCR Support**: Automatic OCR for scanned PDFs with no extractable text
- **Batch Processing**: Process multiple PDFs in a single request
- **PDF Upload**: Upload PDF files directly for processing
- **URL-based Processing**: Provide a URL to a PDF for remote processing
- **Text Extraction**: Extract all text content from PDFs, organized by page
- **Image Extraction**: Optional image extraction and base64 encoding
- **Metadata Extraction**: Extract PDF metadata (author, title, creation date, etc.)
- **MCP Protocol Integration**: Works seamlessly with GitHub Copilot via Model Context Protocol
- **Large File Support**: 5-minute timeout for processing large PDFs (1000+ pages)

## Endpoints

### `GET /`
Health check endpoint.

### `POST /pdf/upload`
Upload a PDF file for processing.

**Parameters:**
- `file`: PDF file (multipart/form-data)
- `extract_images`: Boolean (optional, default: true)
- `use_ocr`: Boolean (optional, default: false) - Force OCR or auto-detect scanned PDFs

**Response:**
```json
{
  "text": "Extracted text content...",
  "pages": 10,
  "images": [
    {
      "page": 1,
      "image_num": 1,
      "format": "PNG",
      "data": "base64_encoded_image_data",
      "dimensions": {"width": 800, "height": 600}
    }
  ],
  "metadata": {
    "Author": "John Doe",
    "Title": "Document Title"
  },
  "ocr_used": false
}
```

### `POST /pdf/url`
Fetch and process a PDF from a URL.

**Request Body:**
```json
{
  "url": "https://example.com/document.pdf",
  "extract_images": true,
  "use_ocr": false
}
```

**Response:** Same as `/pdf/upload`

### `POST /pdf/batch`
Process multiple PDFs from URLs in batch.

**Request Body:**
```json
{
  "urls": [
    "https://example.com/doc1.pdf",
    "https://example.com/doc2.pdf"
  ],
  "extract_images": false,
  "use_ocr": false
}
```

**Response:**
```json
{
  "results": [
    {
      "url": "https://example.com/doc1.pdf",
      "status": "success",
      "text": "...",
      "pages": 10,
      "ocr_used": false
    }
  ],
  "total_processed": 2,
  "total_pages": 25,
  "errors": []
}
```

### `POST /pdf/text-only`
Upload a PDF and extract only text (faster, no images).

**Parameters:**
- `file`: PDF file (multipart/form-data)

**Response:**
```json
{
  "text": "Extracted text content...",
  "pages": 10,
  "metadata": {...},
  "ocr_used": false
}
```

## Running Locally

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Tesseract OCR (for scanned PDF support):**
   - See [OCR_SETUP.md](OCR_SETUP.md) for detailed installation instructions
   - Windows: Download from [UB-Mannheim/tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
   - Linux: `sudo apt-get install tesseract-ocr poppler-utils`
   - macOS: `brew install tesseract poppler`

3. **Run the server:**
   ```bash
   python app.py
   ```

4. Server will be available at `http://localhost:9001`

## Running with Docker

1. Build the image:
   ```bash
   docker build -t pdf-mcp-server .
   ```

2. Run the container:
   ```bash
   docker run -p 9001:9001 pdf-mcp-server
   ```

## Testing

### REST API Testing

Test the FastAPI backend with curl:

```bash
# Upload a PDF
curl -X POST "http://localhost:9001/pdf/upload" \
  -F "file=@document.pdf" \
  -F "extract_images=true"

# Process from URL
curl -X POST "http://localhost:9001/pdf/url" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/document.pdf", "extract_images": true}'

# Text-only extraction
curl -X POST "http://localhost:9001/pdf/text-only" \
  -F "file=@document.pdf"
```

### MCP Protocol Testing

Test the MCP server integration:

```bash
# Test Phase 1: Client Library
python test_phase1.py

# Test Phase 2B: MCP Protocol
python test_phase2b.py
```

## MCP Integration with GitHub Copilot

The server implements the Model Context Protocol, enabling GitHub Copilot to process PDFs directly.

### Configuration

Add to your VS Code `settings.json`:

```json
{
  "github.copilot.advanced": {
    "mcp": {
      "servers": {
        "pdf-mcp-server": {
          "command": "python",
          "args": ["c:\\CoPilot_Cli\\LearningMCP\\pdf_mcp_server\\mcp_server.py"]
        }
      }
    }
  }
}
```

Or run the auto-configuration script:

```powershell
.\add_vscode_config.ps1
```

### Usage with Copilot

Once configured, simply ask Copilot to read a PDF:

```
You: Can you read this PDF?
     https://example.com/document.pdf

Copilot: ✅ PDF processed and saved as Markdown
         **Saved as:** document.md
         **Pages:** 42
         [Shows content preview...]
```

The PDF is automatically saved as a Markdown file using its title or filename.

## Use Cases

- Extract text from PDF specifications for AI analysis
- Convert architectural diagrams (PlantUML, SysML) in PDF format to readable content
- Parse PDF documentation for project requirements
- Extract images from PDF reports for visual analysis
- Enable AI agents to read and process PDF-based knowledge

## Integration with MCP Router

This server is designed to be part of a larger MCP ecosystem, where a gateway/router can direct PDF processing requests to this service, making PDF content accessible to other AI agents in the system.
