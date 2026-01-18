"""
BookStack MCP Server - Documentation Platform Integration
Provides MCP tools for interacting with BookStack wiki/documentation platform
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import httpx
import os

app = FastAPI(
    title="BookStack MCP Server",
    description="MCP server for BookStack documentation platform",
    version="0.1.0"
)

# Configuration
BOOKSTACK_URL = os.getenv("BOOKSTACK_URL", "http://localhost:6875")
BOOKSTACK_TOKEN_ID = os.getenv("BOOKSTACK_TOKEN_ID", "")
BOOKSTACK_TOKEN_SECRET = os.getenv("BOOKSTACK_TOKEN_SECRET", "")

# Pydantic models
class PageCreate(BaseModel):
    book_id: int
    name: str
    html: Optional[str] = ""
    markdown: Optional[str] = ""
    chapter_id: Optional[int] = None

class PageUpdate(BaseModel):
    page_id: int
    name: Optional[str] = None
    html: Optional[str] = None
    markdown: Optional[str] = None

class PageQuery(BaseModel):
    search: Optional[str] = None
    limit: int = Field(default=50, le=100)

class BookCreate(BaseModel):
    name: str
    description: Optional[str] = ""

class ChapterCreate(BaseModel):
    book_id: int
    name: str
    description: Optional[str] = ""

# Helper function for BookStack API calls
async def bookstack_api_call(method: str, endpoint: str, data: Optional[Dict] = None):
    """Make authenticated API call to BookStack"""
    headers = {
        "Authorization": f"Token {BOOKSTACK_TOKEN_ID}:{BOOKSTACK_TOKEN_SECRET}",
        "Content-Type": "application/json"
    }
    
    url = f"{BOOKSTACK_URL}/api{endpoint}"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            if method == "GET":
                response = await client.get(url, headers=headers)
            elif method == "POST":
                response = await client.post(url, headers=headers, json=data)
            elif method == "PUT":
                response = await client.put(url, headers=headers, json=data)
            elif method == "DELETE":
                response = await client.delete(url, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            response.raise_for_status()
            return response.json() if response.text else {}
        except httpx.HTTPError as e:
            raise HTTPException(status_code=500, detail=f"BookStack API error: {str(e)}")

# MCP Tool Endpoints

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "BookStack MCP Server",
        "version": "0.1.0",
        "bookstack_configured": bool(BOOKSTACK_TOKEN_ID and BOOKSTACK_TOKEN_SECRET)
    }

@app.post("/pages/create")
async def create_page(page: PageCreate):
    """
    MCP Tool: Create Page
    Create a new page in BookStack
    """
    data = {
        "book_id": page.book_id,
        "name": page.name
    }
    
    # BookStack supports both HTML and Markdown
    if page.markdown:
        data["markdown"] = page.markdown
    else:
        data["html"] = page.html
    
    if page.chapter_id:
        data["chapter_id"] = page.chapter_id
    
    endpoint = "/pages"
    result = await bookstack_api_call("POST", endpoint, data)
    
    return {
        "status": "success",
        "message": "Page created successfully",
        "page": result
    }

@app.post("/pages/get")
async def get_page(page_id: int):
    """
    MCP Tool: Get Page
    Retrieve a page from BookStack
    """
    endpoint = f"/pages/{page_id}"
    page = await bookstack_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "page": page
    }

@app.post("/pages/update")
async def update_page(page: PageUpdate):
    """
    MCP Tool: Update Page
    Update an existing page in BookStack
    """
    data = {}
    if page.name:
        data["name"] = page.name
    if page.html:
        data["html"] = page.html
    if page.markdown:
        data["markdown"] = page.markdown
    
    endpoint = f"/pages/{page.page_id}"
    result = await bookstack_api_call("PUT", endpoint, data)
    
    return {
        "status": "success",
        "message": "Page updated successfully",
        "page": result
    }

@app.post("/pages/search")
async def search_pages(query: PageQuery):
    """
    MCP Tool: Search Pages
    Search for pages in BookStack
    """
    params = f"?count={query.limit}"
    if query.search:
        params += f"&query={query.search}"
    
    endpoint = f"/search{params}"
    results = await bookstack_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "results": results
    }

@app.delete("/pages/delete/{page_id}")
async def delete_page(page_id: int):
    """
    MCP Tool: Delete Page
    Delete a page from BookStack
    """
    endpoint = f"/pages/{page_id}"
    await bookstack_api_call("DELETE", endpoint)
    
    return {
        "status": "success",
        "message": f"Page {page_id} deleted successfully"
    }

@app.post("/books/create")
async def create_book(book: BookCreate):
    """
    MCP Tool: Create Book
    Create a new book in BookStack
    """
    data = {
        "name": book.name,
        "description": book.description
    }
    
    endpoint = "/books"
    result = await bookstack_api_call("POST", endpoint, data)
    
    return {
        "status": "success",
        "message": "Book created successfully",
        "book": result
    }

@app.get("/books/list")
async def list_books(limit: int = 50):
    """
    MCP Tool: List Books
    List all books in BookStack
    """
    endpoint = f"/books?count={limit}"
    books = await bookstack_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "books": books
    }

@app.get("/books/get/{book_id}")
async def get_book(book_id: int):
    """
    MCP Tool: Get Book
    Retrieve a book with all its pages
    """
    endpoint = f"/books/{book_id}"
    book = await bookstack_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "book": book
    }

@app.post("/chapters/create")
async def create_chapter(chapter: ChapterCreate):
    """
    MCP Tool: Create Chapter
    Create a new chapter in a book
    """
    data = {
        "book_id": chapter.book_id,
        "name": chapter.name,
        "description": chapter.description
    }
    
    endpoint = "/chapters"
    result = await bookstack_api_call("POST", endpoint, data)
    
    return {
        "status": "success",
        "message": "Chapter created successfully",
        "chapter": result
    }

@app.get("/export/page/{page_id}/pdf")
async def export_page_pdf(page_id: int):
    """
    MCP Tool: Export Page as PDF
    Export a page as PDF
    """
    endpoint = f"/pages/{page_id}/export/pdf"
    result = await bookstack_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "message": "PDF export initiated",
        "export_url": f"{BOOKSTACK_URL}/pages/{page_id}/export/pdf"
    }

@app.get("/export/page/{page_id}/markdown")
async def export_page_markdown(page_id: int):
    """
    MCP Tool: Export Page as Markdown
    Export a page as Markdown
    """
    endpoint = f"/pages/{page_id}/export/markdown"
    result = await bookstack_api_call("GET", endpoint)
    
    return {
        "status": "success",
        "markdown": result
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "9003"))
    uvicorn.run(app, host="0.0.0.0", port=port)
