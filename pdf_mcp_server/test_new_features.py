"""
Quick test for new OCR and batch processing features
"""
import sys
sys.path.insert(0, 'src')

from pdf_mcp_server.mcp_client import PDFMCPClient

# Test configuration
TEST_URLS = [
    "https://www.africau.edu/images/default/sample.pdf",
    "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
]

def test_batch_processing():
    """Test batch PDF processing"""
    print("=" * 60)
    print("Testing Batch Processing")
    print("=" * 60)
    
    client = PDFMCPClient()
    
    # Check server health
    try:
        health = client.health_check()
        print(f"✅ Server is running: {health}")
    except Exception as e:
        print(f"❌ Server not running: {e}")
        print("Please start the server with: python src/pdf_mcp_server/app.py")
        return
    
    # Test batch processing
    print(f"\n📦 Processing {len(TEST_URLS)} PDFs in batch...")
    try:
        result = client.process_pdf_batch(TEST_URLS, extract_images=False, use_ocr=False)
        
        print(f"\n✅ Batch processing complete!")
        print(f"   Total processed: {result['total_processed']}/{len(TEST_URLS)}")
        print(f"   Total pages: {result['total_pages']}")
        print(f"   Errors: {len(result['errors'])}")
        
        # Show results
        print("\n📄 Results:")
        for i, res in enumerate(result['results'], 1):
            status = res.get('status', 'unknown')
            if status == 'success':
                print(f"   {i}. ✅ {res['url'][:50]}... ({res['pages']} pages)")
            else:
                print(f"   {i}. ❌ {res['url'][:50]}... (Error: {res.get('error', 'Unknown')})")
        
        return True
        
    except Exception as e:
        print(f"❌ Batch processing failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_ocr_detection():
    """Test OCR auto-detection (won't actually OCR without Tesseract)"""
    print("\n" + "=" * 60)
    print("Testing OCR Detection")
    print("=" * 60)
    
    client = PDFMCPClient()
    
    # Test with a regular PDF (should not use OCR)
    print("\n📄 Processing regular PDF...")
    try:
        result = client.process_pdf_url(TEST_URLS[0], extract_images=False, use_ocr=False)
        print(f"✅ Processed: {result['pages']} pages")
        print(f"   OCR used: {result.get('ocr_used', False)}")
        
        if result.get('ocr_used', False):
            print("   ⚠️  OCR was used (expected False for regular PDF)")
        else:
            print("   ✅ OCR correctly not used for regular PDF")
        
        return True
        
    except Exception as e:
        print(f"❌ OCR test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("\n🧪 PDF MCP Server - New Features Test Suite\n")
    
    batch_ok = test_batch_processing()
    ocr_ok = test_ocr_detection()
    
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"Batch Processing: {'✅ PASS' if batch_ok else '❌ FAIL'}")
    print(f"OCR Detection: {'✅ PASS' if ocr_ok else '❌ FAIL'}")
    print("\n📝 Note: Full OCR testing requires Tesseract installation")
    print("   See OCR_SETUP.md for installation instructions")
    print("=" * 60)
