"""
PDF MCP Server
A Model Context Protocol server for processing PDF files into text and images.
Supports both file uploads and URL-based PDF fetching.
"""
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, HttpUrl
from typing import List, Dict, Optional
import pdfplumber
import io
import base64
import requests
from PIL import Image
import uvicorn

app = FastAPI(title="PDF MCP Server", version="0.1.0")


class PDFUrlRequest(BaseModel):
    url: HttpUrl
    extract_images: bool = True


class PDFResponse(BaseModel):
    text: str
    pages: int
    images: List[Dict[str, str]] = []
    metadata: Optional[Dict] = None


def extract_pdf_content(pdf_bytes: bytes, extract_images: bool = True) -> PDFResponse:
    """
    Extract text and images from a PDF file.
    
    Args:
        pdf_bytes: PDF file as bytes
        extract_images: Whether to extract and encode images
        
    Returns:
        PDFResponse with text, page count, images, and metadata
    """
    text_content = []
    images_data = []
    
    print(f"[PROGRESS] Opening PDF...")
    
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        # Extract metadata
        metadata = pdf.metadata
        num_pages = len(pdf.pages)
        print(f"[PROGRESS] PDF opened. Total pages: {num_pages}")
        
        # Extract text from each page
        for page_num, page in enumerate(pdf.pages, start=1):
            if page_num % 10 == 0 or page_num == 1 or page_num == num_pages:
                print(f"[PROGRESS] Processing page {page_num}/{num_pages}...")
            page_text = page.extract_text()
            if page_text:
                text_content.append(f"--- Page {page_num} ---\n{page_text}\n")
            
            # Extract images if requested
            if extract_images:
                for img_num, img in enumerate(page.images, start=1):
                    try:
                        # Get image object
                        image_obj = page.within_bbox(
                            (img['x0'], img['top'], img['x1'], img['bottom'])
                        ).to_image()
                        
                        # Convert to base64
                        img_byte_arr = io.BytesIO()
                        image_obj.original.save(img_byte_arr, format='PNG')
                        img_byte_arr = img_byte_arr.getvalue()
                        img_base64 = base64.b64encode(img_byte_arr).decode('utf-8')
                        
                        images_data.append({
                            "page": page_num,
                            "image_num": img_num,
                            "format": "PNG",
                            "data": img_base64,
                            "dimensions": {
                                "width": int(img['width']),
                                "height": int(img['height'])
                            }
                        })
                    except Exception as img_error:
                        # Skip problematic images
                        print(f"Warning: Could not extract image {img_num} from page {page_num}: {img_error}")
                        continue
    
    print(f"[PROGRESS] Extraction complete!")
    return PDFResponse(
        text="\n".join(text_content),
        pages=num_pages,
        images=images_data,
        metadata=metadata
    )


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "service": "PDF MCP Server", "version": "0.1.0"}


@app.post("/pdf/upload", response_model=PDFResponse)
async def upload_pdf(
    file: UploadFile = File(...),
    extract_images: bool = True
):
    """
    Upload a PDF file and extract text and images.
    
    Args:
        file: PDF file to process
        extract_images: Whether to extract images (default: True)
        
    Returns:
        Extracted text, page count, images, and metadata
    """
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    try:
        # Read file content
        pdf_bytes = await file.read()
        
        # Process PDF
        result = extract_pdf_content(pdf_bytes, extract_images)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


@app.post("/pdf/url", response_model=PDFResponse)
async def process_pdf_url(request: PDFUrlRequest):
    """
    Fetch a PDF from a URL and extract text and images.
    
    Args:
        request: PDFUrlRequest with URL and options
        
    Returns:
        Extracted text, page count, images, and metadata
    """
    try:
        # Fetch PDF from URL with progress logging
        print(f"[PROGRESS] Downloading PDF from: {request.url}")
        response = requests.get(str(request.url), timeout=120, stream=True)
        response.raise_for_status()
        
        # Log file size
        content_length = response.headers.get('content-length')
        if content_length:
            size_mb = int(content_length) / (1024 * 1024)
            print(f"[PROGRESS] File size: {size_mb:.2f} MB")
        
        # Download content
        print(f"[PROGRESS] Downloading content...")
        content = response.content
        print(f"[PROGRESS] Download complete. Processing PDF...")
        
        # Verify content type
        content_type = response.headers.get('content-type', '').lower()
        if 'pdf' not in content_type and not str(request.url).lower().endswith('.pdf'):
            raise HTTPException(
                status_code=400, 
                detail="URL does not point to a PDF file"
            )
        
        # Process PDF
        result = extract_pdf_content(content, request.extract_images)
        
        return result
        
    except requests.RequestException as e:
        raise HTTPException(status_code=400, detail=f"Failed to fetch PDF from URL: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


@app.post("/pdf/text-only")
async def upload_pdf_text_only(file: UploadFile = File(...)):
    """
    Upload a PDF and extract only text (faster, no images).
    
    Args:
        file: PDF file to process
        
    Returns:
        Extracted text and page count
    """
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    try:
        pdf_bytes = await file.read()
        result = extract_pdf_content(pdf_bytes, extract_images=False)
        
        return {
            "text": result.text,
            "pages": result.pages,
            "metadata": result.metadata
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


def main():
    """Main entry point for the PDF MCP Server"""
    uvicorn.run("pdf_mcp_server.app:app", host="0.0.0.0", port=9001, log_level="info", reload=False)


if __name__ == "__main__":
    main()

