"""
Simple test script for PDF MCP Server
"""
import requests
import json

BASE_URL = "http://localhost:9001"


def test_health_check():
    """Test the health check endpoint."""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
    return response.status_code == 200


def test_pdf_url(pdf_url: str):
    """Test PDF processing from URL."""
    print(f"Testing PDF from URL: {pdf_url}")
    response = requests.post(
        f"{BASE_URL}/pdf/url",
        json={"url": pdf_url, "extract_images": False}  # Skip images for faster testing
    )
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Pages: {data['pages']}")
        print(f"Text length: {len(data['text'])} characters")
        print(f"Images: {len(data['images'])}")
        print(f"First 200 chars of text: {data['text'][:200]}...\n")
    else:
        print(f"Error: {response.text}\n")
    
    return response.status_code == 200


def test_pdf_upload(pdf_path: str):
    """Test PDF upload."""
    print(f"Testing PDF upload from: {pdf_path}")
    
    try:
        with open(pdf_path, 'rb') as f:
            files = {'file': (pdf_path, f, 'application/pdf')}
            response = requests.post(
                f"{BASE_URL}/pdf/text-only",
                files=files
            )
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Pages: {data['pages']}")
            print(f"Text length: {len(data['text'])} characters")
            print(f"First 200 chars of text: {data['text'][:200]}...\n")
        else:
            print(f"Error: {response.text}\n")
        
        return response.status_code == 200
        
    except FileNotFoundError:
        print(f"Error: File not found: {pdf_path}\n")
        return False


if __name__ == "__main__":
    print("PDF MCP Server Test Suite\n")
    print("=" * 50 + "\n")
    
    # Test health check
    if not test_health_check():
        print("Health check failed. Is the server running?")
        exit(1)
    
    # Test with a sample PDF URL (using a public sample PDF)
    sample_pdf_url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    test_pdf_url(sample_pdf_url)
    
    # Test with local file (if available)
    # Uncomment and provide a path to test file upload
    # test_pdf_upload("path/to/your/test.pdf")
    
    print("=" * 50)
    print("Testing complete!")
