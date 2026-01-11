"""
PDF MCP Server - A Model Context Protocol server for PDF processing
"""
from setuptools import setup, find_packages
import os

# Read README for long description
def read_file(filename):
    with open(os.path.join(os.path.dirname(__file__), filename), encoding='utf-8') as f:
        return f.read()

setup(
    name="pdf-mcp-server",
    version="0.2.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="MCP server for PDF processing with automatic Markdown conversion",
    long_description=read_file("README.md"),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/pdf-mcp-server",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "fastapi>=0.109.0",
        "uvicorn>=0.27.0",
        "pdfplumber>=0.11.0",
        "Pillow>=10.2.0",
        "requests>=2.31.0",
        "python-multipart>=0.0.6",
    ],
    entry_points={
        "console_scripts": [
            "pdf-mcp-server=pdf_mcp_server.app:main",
            "pdf-mcp=pdf_mcp_server.mcp_server:run_stdio_server",
        ],
    },
    include_package_data=True,
    package_data={
        "pdf_mcp_server": ["*.json"],
    },
)
