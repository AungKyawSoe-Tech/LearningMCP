"""
Test the MCP Client Library
Run this after starting the PDF MCP server to verify the client works.
"""
from mcp_client import PDFMCPClient, MCPRouter, create_pdf_client


def test_phase_1():
    """
    Phase 1 Test: Basic MCP Client Library
    
    Tests:
    1. Client initialization
    2. Health check
    3. PDF URL processing
    4. Router registration
    """
    print("=" * 60)
    print("PHASE 1 TEST: MCP Client Library")
    print("=" * 60)
    print()
    
    # Test 1: Initialize client
    print("Test 1: Initialize PDF MCP Client")
    try:
        client = create_pdf_client()
        print(f"✓ Client created for endpoint: {client.endpoint}")
    except Exception as e:
        print(f"✗ Failed to create client: {e}")
        return False
    print()
    
    # Test 2: Health check
    print("Test 2: Health Check")
    try:
        status = client.health_check()
        print(f"✓ Server is running: {status}")
    except ConnectionError as e:
        print(f"✗ Server not reachable: {e}")
        print("  Make sure the PDF MCP server is running on localhost:9001")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False
    print()
    
    # Test 3: Process PDF from URL
    print("Test 3: Process PDF from URL")
    test_pdf_url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    try:
        result = client.process_pdf_url(test_pdf_url, extract_images=False)
        print(f"✓ PDF processed successfully")
        print(f"  Pages: {result['pages']}")
        print(f"  Text length: {len(result['text'])} characters")
        print(f"  First 100 chars: {result['text'][:100]}...")
    except ValueError as e:
        print(f"✗ Invalid URL or PDF: {e}")
        return False
    except ConnectionError as e:
        print(f"✗ Connection error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False
    print()
    
    # Test 4: Router registration
    print("Test 4: MCPRouter")
    try:
        router = MCPRouter()
        router.register_server('pdf', client)
        print(f"✓ Router created and PDF server registered")
        
        pdf_client = router.get_server('pdf')
        if pdf_client:
            print(f"✓ Retrieved PDF client from router")
        else:
            print(f"✗ Failed to retrieve PDF client")
            return False
        
        health = router.health_check_all()
        print(f"✓ Health check all servers:")
        for name, status in health.items():
            print(f"  {name}: {status['status']}")
    except Exception as e:
        print(f"✗ Router error: {e}")
        return False
    print()
    
    print("=" * 60)
    print("✓ PHASE 1 COMPLETE - All tests passed!")
    print("=" * 60)
    print()
    print("Next: Phase 2 - VS Code Extension Structure")
    return True


if __name__ == "__main__":
    print()
    print("TESTING MCP CLIENT LIBRARY")
    print("Make sure the PDF MCP server is running first:")
    print("  cd pdf_mcp_server")
    print("  python app.py")
    print()
    input("Press Enter when server is ready...")
    print()
    
    success = test_phase_1()
    
    if not success:
        print()
        print("Some tests failed. Please fix issues before continuing.")
        exit(1)
