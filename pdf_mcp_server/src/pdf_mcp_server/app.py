"""
PDF MCP Server
A Model Context Protocol server for processing PDF files into text and images.
Supports both file uploads and URL-based PDF fetching, with OCR for scanned PDFs.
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
import pytesseract
from pdf2image import convert_from_bytes

app = FastAPI(title="PDF MCP Server", version="0.3.0")


class PDFUrlRequest(BaseModel):
    url: HttpUrl
    extract_images: bool = True
    use_ocr: bool = False


class BatchPDFRequest(BaseModel):
    urls: List[HttpUrl]
    extract_images: bool = True
    use_ocr: bool = False


class PDFResponse(BaseModel):
    text: str
    pages: int
    images: List[Dict[str, str]] = []
    metadata: Optional[Dict] = None
    ocr_used: bool = False


class BatchPDFResponse(BaseModel):
    results: List[Dict[str, any]]
    total_processed: int
    total_pages: int
    errors: List[Dict[str, str]] = []


def extract_text_with_ocr(pdf_bytes: bytes) -> tuple[str, int]:
    """
    Extract text from a scanned PDF using OCR.
    
    Args:
        pdf_bytes: PDF file as bytes
        
    Returns:
        Tuple of (extracted text, number of pages)
    """
    print(f"[OCR] Converting PDF to images for OCR processing...")
    
    try:
        # Convert PDF to images
        images = convert_from_bytes(pdf_bytes, dpi=300)
        text_content = []
        
        print(f"[OCR] Processing {len(images)} pages...")
        
        for page_num, image in enumerate(images, start=1):
            if page_num % 5 == 0 or page_num == 1 or page_num == len(images):
                print(f"[OCR] OCR processing page {page_num}/{len(images)}...")
            
            # Perform OCR on the image
            page_text = pytesseract.image_to_string(image, lang='eng')
            if page_text.strip():
                text_content.append(f"--- Page {page_num} ---\n{page_text}\n")
        
        print(f"[OCR] OCR processing complete!")
        return "\n".join(text_content), len(images)
    
    except Exception as e:
        print(f"[OCR] Error during OCR: {str(e)}")
        raise


def detect_scanned_pdf(pdf_bytes: bytes) -> bool:
    """
    Detect if a PDF is scanned (has no extractable text).
    
    Args:
        pdf_bytes: PDF file as bytes
        
    Returns:
        True if PDF appears to be scanned (no text), False otherwise
    """
    try:
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            # Check first few pages for text
            pages_to_check = min(3, len(pdf.pages))
            total_text = ""
            
            for page in pdf.pages[:pages_to_check]:
                page_text = page.extract_text()
                if page_text:
                    total_text += page_text
            
            # If we found less than 50 characters in first 3 pages, likely scanned
            return len(total_text.strip()) < 50
    except:
        return False


def extract_pdf_content(pdf_bytes: bytes, extract_images: bool = True, use_ocr: bool = False) -> PDFResponse:
    """
    Extract text and images from a PDF file.
    
    Args:
        pdf_bytes: PDF file as bytes
        extract_images: Whether to extract and encode images
        use_ocr: Force OCR usage, or auto-detect if needed
        
    Returns:
        PDFResponse with text, page count, images, and metadata
    """
    text_content = []
    images_data = []
    ocr_used = False
    
    print(f"[PROGRESS] Opening PDF...")
    
    # Check if OCR is needed
    if use_ocr or detect_scanned_pdf(pdf_bytes):
        print(f"[PROGRESS] Scanned PDF detected or OCR requested. Using OCR...")
        text, num_pages = extract_text_with_ocr(pdf_bytes)
        ocr_used = True
        
        return PDFResponse(
            text=text,
            pages=num_pages,
            images=[],
            metadata={"ocr_processed": True},
            ocr_used=True
        )
    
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
        metadata=metadata,
        ocr_used=ocr_used
    )


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "service": "PDF MCP Server", "version": "0.3.0"}


@app.post("/pdf/upload", response_model=PDFResponse)
async def upload_pdf(
    file: UploadFile = File(...),
    extract_images: bool = True,
    use_ocr: bool = False
):
    """
    Upload a PDF file and extract text and images.
    
    Args:
        file: PDF file to process
        extract_images: Whether to extract images (default: True)
        use_ocr: Force OCR usage for scanned PDFs (default: False, auto-detect)
        
    Returns:
        Extracted text, page count, images, and metadata
    """
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    try:
        # Read file content
        pdf_bytes = await file.read()
        
        # Process PDF
        result = extract_pdf_content(pdf_bytes, extract_images, use_ocr)
        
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
        result = extract_pdf_content(content, request.extract_images, request.use_ocr)
        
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
        result = extract_pdf_content(pdf_bytes, extract_images=False, use_ocr=False)
        
        return {
            "text": result.text,
            "pages": result.pages,
            "metadata": result.metadata,
            "ocr_used": result.ocr_used
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")


@app.post("/pdf/batch", response_model=BatchPDFResponse)
async def process_pdf_batch(request: BatchPDFRequest):
    """
    Process multiple PDFs from URLs in batch.
    
    Args:
        request: BatchPDFRequest with list of URLs and options
        
    Returns:
        BatchPDFResponse with results for each PDF
    """
    results = []
    errors = []
    total_pages = 0
    
    print(f"[BATCH] Processing {len(request.urls)} PDFs...")
    
    for idx, url in enumerate(request.urls, start=1):
        try:
            print(f"[BATCH] Processing PDF {idx}/{len(request.urls)}: {url}")
            
            # Fetch PDF
            response = requests.get(str(url), timeout=120)
            response.raise_for_status()
            
            # Process PDF
            pdf_result = extract_pdf_content(
                response.content, 
                request.extract_images, 
                request.use_ocr
            )
            
            results.append({
                "url": str(url),
                "status": "success",
                "text": pdf_result.text,
                "pages": pdf_result.pages,
                "images": pdf_result.images,
                "metadata": pdf_result.metadata,
                "ocr_used": pdf_result.ocr_used
            })
            
            total_pages += pdf_result.pages
            
        except Exception as e:
            error_msg = f"Failed to process {url}: {str(e)}"
            print(f"[BATCH ERROR] {error_msg}")
            errors.append({
                "url": str(url),
                "error": str(e)
            })
            results.append({
                "url": str(url),
                "status": "error",
                "error": str(e)
            })
    
    print(f"[BATCH] Batch processing complete. {len(results) - len(errors)}/{len(request.urls)} successful")
    
    return BatchPDFResponse(
        results=results,
        total_processed=len(results) - len(errors),
        total_pages=total_pages,
        errors=errors
    )


def main():
    """Main entry point for the PDF MCP Server"""
    uvicorn.run("pdf_mcp_server.app:app", host="0.0.0.0", port=9001, log_level="info", reload=False)


if __name__ == "__main__":
    main()

