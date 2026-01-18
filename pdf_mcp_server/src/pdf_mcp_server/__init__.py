"""
PDF MCP Server - A Model Context Protocol server for PDF processing

This package provides tools for processing PDF files and integrating with
AI assistants through the Model Context Protocol.
"""

__version__ = "0.3.0"
__author__ = "PDF MCP Server Contributors"

from .mcp_client import PDFMCPClient, MCPServerConfig
from .mcp_server import MCPProtocolHandler, run_stdio_server

__all__ = [
    "PDFMCPClient",
    "MCPServerConfig", 
    "MCPProtocolHandler",
    "run_stdio_server",
]
