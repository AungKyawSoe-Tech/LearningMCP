"""
MCP Client Library for Python
A simple client to interact with MCP servers (starting with PDF MCP Server)
"""
import requests
from typing import Optional, Dict, List, Any
from dataclasses import dataclass


@dataclass
class MCPServerConfig:
    """Configuration for an MCP server."""
    endpoint: str
    name: str
    timeout: int = 30
    

class PDFMCPClient:
    """Client for the PDF MCP Server."""
    
    def __init__(self, endpoint: str = "http://localhost:9001", timeout: int = 30):
        """
        Initialize PDF MCP Client.
        
        Args:
            endpoint: Base URL of the PDF MCP server
            timeout: Request timeout in seconds
        """
        self.endpoint = endpoint.rstrip('/')
        self.timeout = timeout
    
    def health_check(self) -> Dict[str, Any]:
        """
        Check if the PDF MCP server is running.
        
        Returns:
            Server status information
            
        Raises:
            ConnectionError: If server is not reachable
        """
        try:
            response = requests.get(f"{self.endpoint}/", timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise ConnectionError(f"Cannot connect to PDF MCP server at {self.endpoint}: {str(e)}")
    
    def process_pdf_url(self, url: str, extract_images: bool = True, use_ocr: bool = False) -> Dict[str, Any]:
        """
        Process a PDF from a URL.
        
        Args:
            url: URL to the PDF file
            extract_images: Whether to extract images from the PDF
            use_ocr: Force OCR usage for scanned PDFs (auto-detects if False)
            
        Returns:
            Dictionary with:
                - text: Extracted text content
                - pages: Number of pages
                - images: List of extracted images (if extract_images=True)
                - metadata: PDF metadata
                - ocr_used: Whether OCR was used
                
        Raises:
            ValueError: If URL is invalid or not a PDF
            ConnectionError: If server is not reachable
        """
        try:
            response = requests.post(
                f"{self.endpoint}/pdf/url",
                json={"url": url, "extract_images": extract_images, "use_ocr": use_ocr},
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        except requests.HTTPError as e:
            if e.response.status_code == 400:
                raise ValueError(f"Invalid URL or not a PDF: {e.response.text}")
            raise
        except requests.RequestException as e:
            raise ConnectionError(f"Failed to process PDF from URL: {str(e)}")
    
    def process_pdf_file(self, file_path: str, extract_images: bool = True, use_ocr: bool = False) -> Dict[str, Any]:
        """
        Upload and process a local PDF file.
        
        Args:
            file_path: Path to the PDF file
            extract_images: Whether to extract images from the PDF
            use_ocr: Force OCR usage for scanned PDFs (auto-detects if False)
            
        Returns:
            Dictionary with extracted content (same as process_pdf_url)
            
        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file is not a PDF
            ConnectionError: If server is not reachable
        """
        try:
            with open(file_path, 'rb') as f:
                files = {'file': (file_path, f, 'application/pdf')}
                data = {
                    'extract_images': str(extract_images).lower(),
                    'use_ocr': str(use_ocr).lower()
                }
                
                response = requests.post(
                    f"{self.endpoint}/pdf/upload",
                    files=files,
                    data=data,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()
        except FileNotFoundError:
            raise FileNotFoundError(f"PDF file not found: {file_path}")
        except requests.HTTPError as e:
            if e.response.status_code == 400:
                raise ValueError(f"Invalid PDF file: {e.response.text}")
            raise
        except requests.RequestException as e:
            raise ConnectionError(f"Failed to upload PDF: {str(e)}")
    
    def process_pdf_batch(self, urls: List[str], extract_images: bool = True, use_ocr: bool = False) -> Dict[str, Any]:
        """
        Process multiple PDFs from URLs in batch.
        
        Args:
            urls: List of URLs to PDF files
            extract_images: Whether to extract images from the PDFs
            use_ocr: Force OCR usage for scanned PDFs (auto-detects if False)
            
        Returns:
            Dictionary with:
                - results: List of results for each PDF
                - total_processed: Number of successfully processed PDFs
                - total_pages: Total pages across all PDFs
                - errors: List of errors for failed PDFs
                
        Raises:
            ValueError: If urls list is empty
            ConnectionError: If server is not reachable
        """
        if not urls:
            raise ValueError("URLs list cannot be empty")
        
        try:
            response = requests.post(
                f"{self.endpoint}/pdf/batch",
                json={
                    "urls": urls,
                    "extract_images": extract_images,
                    "use_ocr": use_ocr
                },
                timeout=self.timeout * len(urls)  # Scale timeout with number of PDFs
            )
            response.raise_for_status()
            return response.json()
        except requests.HTTPError as e:
            if e.response.status_code == 400:
                raise ValueError(f"Invalid batch request: {e.response.text}")
            raise
        except requests.RequestException as e:
            raise ConnectionError(f"Failed to process PDF batch: {str(e)}")
    
    def process_pdf_text_only(self, file_path: str) -> Dict[str, Any]:
        """
        Upload and extract only text from a PDF (faster, no images).
        
        Args:
            file_path: Path to the PDF file
            
        Returns:
            Dictionary with text, pages, and metadata
            
        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file is not a PDF
            ConnectionError: If server is not reachable
        """
        try:
            with open(file_path, 'rb') as f:
                files = {'file': (file_path, f, 'application/pdf')}
                
                response = requests.post(
                    f"{self.endpoint}/pdf/text-only",
                    files=files,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()
        except FileNotFoundError:
            raise FileNotFoundError(f"PDF file not found: {file_path}")
        except requests.HTTPError as e:
            if e.response.status_code == 400:
                raise ValueError(f"Invalid PDF file: {e.response.text}")
            raise
        except requests.RequestException as e:
            raise ConnectionError(f"Failed to process PDF: {str(e)}")


class MCPRouter:
    """
    Router to manage multiple MCP servers.
    Future: Will coordinate multiple MCP servers (PDF, JIRA, GitHub, etc.)
    """
    
    def __init__(self):
        """Initialize MCP Router."""
        self.servers: Dict[str, Any] = {}
    
    def register_server(self, name: str, client: Any):
        """
        Register an MCP server client.
        
        Args:
            name: Name of the server (e.g., 'pdf', 'jira')
            client: Client instance for the server
        """
        self.servers[name] = client
    
    def get_server(self, name: str) -> Optional[Any]:
        """
        Get a registered MCP server client.
        
        Args:
            name: Name of the server
            
        Returns:
            Client instance or None if not found
        """
        return self.servers.get(name)
    
    def health_check_all(self) -> Dict[str, Dict[str, Any]]:
        """
        Check health of all registered servers.
        
        Returns:
            Dictionary with server names and their health status
        """
        results = {}
        for name, client in self.servers.items():
            try:
                if hasattr(client, 'health_check'):
                    results[name] = {
                        "status": "healthy",
                        "data": client.health_check()
                    }
                else:
                    results[name] = {
                        "status": "unknown",
                        "error": "No health_check method"
                    }
            except Exception as e:
                results[name] = {
                    "status": "unhealthy",
                    "error": str(e)
                }
        return results


# Convenience function for quick usage
def create_pdf_client(endpoint: str = "http://localhost:9001") -> PDFMCPClient:
    """
    Create a PDF MCP client with default settings.
    
    Args:
        endpoint: Base URL of the PDF MCP server
        
    Returns:
        PDFMCPClient instance
    """
    return PDFMCPClient(endpoint)
