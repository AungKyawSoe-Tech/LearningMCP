"""
MCP Protocol Implementation for PDF Server
Implements Model Context Protocol to make PDF processing accessible to AI assistants like Copilot
"""
import json
import sys
from typing import Any, Dict, List, Optional
from mcp_client import PDFMCPClient


class MCPProtocolHandler:
    """Handles MCP (Model Context Protocol) JSON-RPC requests."""
    
    def __init__(self, pdf_client: PDFMCPClient):
        """
        Initialize MCP Protocol Handler.
        
        Args:
            pdf_client: PDF MCP Client instance
        """
        self.pdf_client = pdf_client
        self.server_info = {
            "name": "pdf-mcp-server",
            "version": "0.3.0"
        }
        self.capabilities = {
            "tools": {}
        }
    
    def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Handle an MCP JSON-RPC request.
        
        Args:
            request: JSON-RPC request object
            
        Returns:
            JSON-RPC response object
        """
        method = request.get("method")
        params = request.get("params", {})
        request_id = request.get("id")
        
        try:
            if method == "initialize":
                result = self._handle_initialize(params)
            elif method == "tools/list":
                result = self._handle_tools_list()
            elif method == "tools/call":
                result = self._handle_tools_call(params)
            else:
                return self._error_response(request_id, -32601, f"Method not found: {method}")
            
            return self._success_response(request_id, result)
            
        except Exception as e:
            return self._error_response(request_id, -32603, f"Internal error: {str(e)}")
    
    def _handle_initialize(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Handle initialize request."""
        return {
            "protocolVersion": "2024-11-05",
            "serverInfo": self.server_info,
            "capabilities": self.capabilities
        }
    
    def _handle_tools_list(self) -> Dict[str, Any]:
        """Handle tools/list request - return available tools."""
        return {
            "tools": [
                {
                    "name": "process_pdf_url",
                    "description": "Read a PDF file from a URL, extract its content, and automatically save it as a Markdown file. The Markdown filename is derived from the PDF title (e.g., 'C++ Refresher Course.pdf' → 'C++ Refresher Course.md').",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "url": {
                                "type": "string",
                                "description": "URL to the PDF file"
                            },
                            "extract_images": {
                                "type": "boolean",
                                "description": "Whether to extract images (default: false for faster processing)",
                                "default": False
                            },
                            "use_ocr": {
                                "type": "boolean",
                                "description": "Use OCR for scanned PDFs (default: false, auto-detects if needed)",
                                "default": False
                            }
                        },
                        "required": ["url"]
                    }
                },
                {
                    "name": "process_pdf_file",
                    "description": "Read a PDF file from local filesystem, extract its content, and automatically save it as a Markdown file. The Markdown filename is derived from the PDF title (e.g., 'C++ Refresher Course.pdf' → 'C++ Refresher Course.md').",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "file_path": {
                                "type": "string",
                                "description": "Path to the local PDF file"
                            },
                            "extract_images": {
                                "type": "boolean",
                                "description": "Whether to extract images (default: false for faster processing)",
                                "default": False
                            },
                            "use_ocr": {
                                "type": "boolean",
                                "description": "Use OCR for scanned PDFs (default: false, auto-detects if needed)",
                                "default": False
                            }
                        },
                        "required": ["file_path"]
                    }
                },
                {
                    "name": "process_pdf_batch",
                    "description": "Process multiple PDF files from URLs in batch. Returns combined results for all PDFs.",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "urls": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "List of URLs to PDF files"
                            },
                            "extract_images": {
                                "type": "boolean",
                                "description": "Whether to extract images (default: false for faster processing)",
                                "default": False
                            },
                            "use_ocr": {
                                "type": "boolean",
                                "description": "Use OCR for scanned PDFs (default: false, auto-detects if needed)",
                                "default": False
                            },
                            "save_individually": {
                                "type": "boolean",
                                "description": "Save each PDF as separate Markdown file (default: true)",
                                "default": True
                            }
                        },
                        "required": ["urls"]
                    }
                },
                {
                    "name": "convert_pdf_to_markdown",
                    "description": "Save the PDF as a Markdown file. If output_path is not provided, automatically generates filename from PDF name (e.g., document.pdf → document.md).",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "url": {
                                "type": "string",
                                "description": "URL to the PDF file or local file path"
                            },
                            "output_path": {
                                "type": "string",
                                "description": "Optional: Custom path for output Markdown file. If omitted, auto-generates from PDF filename."
                            },
                            "is_url": {
                                "type": "boolean",
                                "description": "True if source is a URL, false if local file path",
                                "default": True
                            }
                        },
                        "required": ["url"]
                    }
                }
            ]
        }
    
    def _handle_tools_call(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Handle tools/call request - execute a tool."""
        tool_name = params.get("name")
        arguments = params.get("arguments", {})
        
        if tool_name == "process_pdf_url":
            url = arguments.get("url")
            extract_images = arguments.get("extract_images", False)
            use_ocr = arguments.get("use_ocr", False)
            
            if not url:
                raise ValueError("Missing required argument: url")
            
            result = self.pdf_client.process_pdf_url(url, extract_images, use_ocr)
            
            # Auto-save as Markdown using PDF title
            md_filename = self._generate_markdown_filename(result, url)
            self._save_as_markdown(result, md_filename)
            
            # Prepare content preview
            content_preview = result['text'][:500] + "..." if len(result['text']) > 500 else result['text']
            ocr_notice = " (OCR used)" if result.get('ocr_used', False) else ""
            
            # Format for MCP response
            return {
                "content": [
                    {
                        "type": "text",
                        "text": f"✅ PDF processed and saved as Markdown{ocr_notice}\n\n"
                               f"**Source:** {url}\n"
                               f"**Saved as:** {md_filename}\n"
                               f"**Pages:** {result['pages']}\n"
                               f"**Metadata:** {json.dumps(result.get('metadata', {}), indent=2)}\n\n"
                               f"**Content Preview:**\n{content_preview}"
                    }
                ]
            }
        
        elif tool_name == "process_pdf_file":
            file_path = arguments.get("file_path")
            extract_images = arguments.get("extract_images", False)
            use_ocr = arguments.get("use_ocr", False)
            
            if not file_path:
                raise ValueError("Missing required argument: file_path")
            
            result = self.pdf_client.process_pdf_file(file_path, extract_images, use_ocr)
            
            # Auto-save as Markdown using PDF title
            md_filename = self._generate_markdown_filename(result, file_path)
            self._save_as_markdown(result, md_filename)
            
            # Prepare content preview
            content_preview = result['text'][:500] + "..." if len(result['text']) > 500 else result['text']
            ocr_notice = " (OCR used)" if result.get('ocr_used', False) else ""
            
            return {
                "content": [
                    {
                        "type": "text",
                        "text": f"✅ PDF processed and saved as Markdown{ocr_notice}\n\n"
                               f"**Source:** {file_path}\n"
                               f"**Saved as:** {md_filename}\n"
                               f"**Pages:** {result['pages']}\n"
                               f"**Metadata:** {json.dumps(result.get('metadata', {}), indent=2)}\n\n"
                               f"**Content Preview:**\n{content_preview}"
                    }
                ]
            }
        
        elif tool_name == "process_pdf_batch":
            urls = arguments.get("urls", [])
            extract_images = arguments.get("extract_images", False)
            use_ocr = arguments.get("use_ocr", False)
            save_individually = arguments.get("save_individually", True)
            
            if not urls:
                raise ValueError("Missing required argument: urls")
            
            result = self.pdf_client.process_pdf_batch(urls, extract_images, use_ocr)
            
            # Save each PDF individually if requested
            saved_files = []
            if save_individually:
                for pdf_result in result['results']:
                    if pdf_result.get('status') == 'success':
                        md_filename = self._generate_markdown_filename(pdf_result, pdf_result['url'])
                        self._save_as_markdown(pdf_result, md_filename)
                        saved_files.append(md_filename)
            
            # Prepare summary
            summary_text = f"✅ Batch processing complete\n\n"
            summary_text += f"**Total PDFs:** {len(urls)}\n"
            summary_text += f"**Successful:** {result['total_processed']}\n"
            summary_text += f"**Failed:** {len(result['errors'])}\n"
            summary_text += f"**Total Pages:** {result['total_pages']}\n\n"
            
            if saved_files:
                summary_text += f"**Saved Files:**\n"
                for file in saved_files:
                    summary_text += f"- {file}\n"
            
            if result['errors']:
                summary_text += f"\n**Errors:**\n"
                for error in result['errors']:
                    summary_text += f"- {error['url']}: {error['error']}\n"
            
            return {
                "content": [
                    {
                        "type": "text",
                        "text": summary_text
                    }
                ]
            }
        
        elif tool_name == "convert_pdf_to_markdown":
            url = arguments.get("url")
            output_path = arguments.get("output_path")
            is_url = arguments.get("is_url", True)
            
            if not url:
                raise ValueError("Missing required argument: url")
            
            # Auto-generate output filename if not provided
            if not output_path:
                import os
                from urllib.parse import urlparse
                
                if is_url:
                    # Extract filename from URL
                    parsed = urlparse(url)
                    pdf_filename = os.path.basename(parsed.path)
                else:
                    # Extract filename from file path
                    pdf_filename = os.path.basename(url)
                
                # Replace .pdf with .md
                if pdf_filename.lower().endswith('.pdf'):
                    output_path = pdf_filename[:-4] + '.md'
                else:
                    output_path = pdf_filename + '.md'
            
            # Process PDF
            if is_url:
                result = self.pdf_client.process_pdf_url(url, extract_images=False)
            else:
                result = self.pdf_client.process_pdf_file(url, extract_images=False)
            
            # Build Markdown content
            text = result.get('text', '')
            metadata = result.get('metadata', {})
            pages = result.get('pages', 0)
            
            md_content = []
            md_content.append(f"# {metadata.get('Title', 'Untitled Document')}\n\n")
            md_content.append(f"**Author(s):** {metadata.get('Author', 'Unknown')}\n")
            md_content.append(f"**Creator:** {metadata.get('Creator', 'Unknown')}\n")
            md_content.append(f"**Total Pages:** {pages}\n\n")
            md_content.append("---\n\n")
            md_content.append(text)
            
            # Write to file
            import os
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(''.join(md_content))
            
            file_size_kb = os.path.getsize(output_path) / 1024
            
            return {
                "content": [
                    {
                        "type": "text",
                        "text": f"✅ PDF saved as Markdown file!\n\n"
                               f"**Output file:** {output_path}\n"
                               f"**File size:** {file_size_kb:.2f} KB\n"
                               f"**Pages converted:** {pages}\n\n"
                               f"The Markdown file is ready to use!"
                    }
                ]
            }
        
        else:
            raise ValueError(f"Unknown tool: {tool_name}")
    
    def _generate_markdown_filename(self, result: Dict[str, Any], source: str) -> str:
        """
        Generate Markdown filename from PDF title or source filename.
        
        Args:
            result: PDF processing result with metadata
            source: PDF URL or file path
            
        Returns:
            Markdown filename (e.g., 'C++ Refresher Course.md')
        """
        import os
        from urllib.parse import urlparse, parse_qs, unquote
        
        metadata = result.get('metadata', {})
        title = metadata.get('Title', '').strip()
        
        # If PDF has a title in metadata, use it
        if title and title != 'Untitled Document':
            # Clean up title for filename
            md_filename = title
            # Remove invalid filename characters
            for char in ['<', '>', ':', '"', '/', '\\', '|', '?', '*']:
                md_filename = md_filename.replace(char, '')
            md_filename = md_filename.strip()
            if not md_filename.lower().endswith('.md'):
                md_filename += '.md'
        else:
            # Fall back to extracting filename from source
            if source.startswith('http://') or source.startswith('https://'):
                parsed = urlparse(source)
                
                # First, check if filename is in query parameters
                query_params = parse_qs(parsed.query)
                pdf_filename = None
                
                # Look for common query parameter names
                for param_name in ['file', 'filename', 'name', 'document']:
                    if param_name in query_params:
                        param_value = query_params[param_name][0]
                        # Extract just the filename from path-like parameter
                        pdf_filename = os.path.basename(unquote(param_value))
                        break
                
                # If not in query params, use path basename
                if not pdf_filename:
                    pdf_filename = os.path.basename(parsed.path)
            else:
                pdf_filename = os.path.basename(source)
            
            # Clean up the filename
            pdf_filename = unquote(pdf_filename)
            
            # Replace .pdf with .md
            if pdf_filename.lower().endswith('.pdf'):
                md_filename = pdf_filename[:-4] + '.md'
            else:
                md_filename = pdf_filename + '.md'
        
        return md_filename
    
    def _save_as_markdown(self, result: Dict[str, Any], output_path: str) -> None:
        """
        Save PDF content as Markdown file.
        
        Args:
            result: PDF processing result
            output_path: Where to save the Markdown file
        """
        metadata = result.get('metadata', {})
        text = result.get('text', '')
        pages = result.get('pages', 0)
        
        # Build Markdown content
        md_content = []
        md_content.append(f"# {metadata.get('Title', 'Untitled Document')}\n\n")
        if metadata.get('Author'):
            md_content.append(f"**Author(s):** {metadata['Author']}\n")
        if metadata.get('Creator'):
            md_content.append(f"**Creator:** {metadata['Creator']}\n")
        md_content.append(f"**Total Pages:** {pages}\n\n")
        md_content.append("---\n\n")
        md_content.append(text)
        
        # Write to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(''.join(md_content))
    
    def _success_response(self, request_id: Any, result: Any) -> Dict[str, Any]:
        """Create a successful JSON-RPC response."""
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": result
        }
    
    def _error_response(self, request_id: Any, code: int, message: str) -> Dict[str, Any]:
        """Create an error JSON-RPC response."""
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": code,
                "message": message
            }
        }


def run_stdio_server():
    """
    Run MCP server in stdio mode (for VS Code integration).
    Reads JSON-RPC requests from stdin and writes responses to stdout.
    """
    # Create PDF client with extended timeout for large PDFs
    pdf_client = PDFMCPClient(timeout=300)  # 5 minutes for large files
    
    # Create MCP protocol handler
    handler = MCPProtocolHandler(pdf_client)
    
    # Log to stderr (stdout is for JSON-RPC)
    sys.stderr.write("PDF MCP Server starting in stdio mode...\n")
    sys.stderr.flush()
    
    # Process requests from stdin
    for line in sys.stdin:
        try:
            request = json.loads(line)
            response = handler.handle_request(request)
            
            # Write response to stdout
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()
            
        except json.JSONDecodeError as e:
            sys.stderr.write(f"Invalid JSON: {e}\n")
            sys.stderr.flush()
        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")
            sys.stderr.flush()


if __name__ == "__main__":
    run_stdio_server()
