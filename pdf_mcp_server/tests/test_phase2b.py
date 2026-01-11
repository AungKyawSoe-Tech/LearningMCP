"""
Test MCP Protocol Implementation
Tests the MCP server's JSON-RPC interface
"""
import json
import subprocess
import sys


def test_mcp_protocol():
    """Test the MCP server protocol."""
    print("=" * 60)
    print("PHASE 2B TEST: MCP Protocol Implementation")
    print("=" * 60)
    print()
    
    # Start the MCP server process
    print("Starting MCP server in stdio mode...")
    process = subprocess.Popen(
        [sys.executable, "mcp_server.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1
    )
    
    def send_request(request):
        """Send a JSON-RPC request and get response."""
        request_json = json.dumps(request) + "\n"
        process.stdin.write(request_json)
        process.stdin.flush()
        
        response_line = process.stdout.readline()
        return json.loads(response_line)
    
    try:
        # Test 1: Initialize
        print("Test 1: Initialize MCP Server")
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "clientInfo": {
                    "name": "test-client",
                    "version": "0.1.0"
                }
            }
        }
        
        response = send_request(init_request)
        if "result" in response:
            print(f"✓ Server initialized: {response['result']['serverInfo']['name']} v{response['result']['serverInfo']['version']}")
        else:
            print(f"✗ Initialize failed: {response}")
            return False
        print()
        
        # Test 2: List tools
        print("Test 2: List Available Tools")
        list_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list"
        }
        
        response = send_request(list_request)
        if "result" in response:
            tools = response['result']['tools']
            print(f"✓ Found {len(tools)} tools:")
            for tool in tools:
                print(f"  - {tool['name']}: {tool['description']}")
        else:
            print(f"✗ List tools failed: {response}")
            return False
        print()
        
        # Test 3: Call tool (process PDF URL)
        print("Test 3: Call Tool - Process PDF from URL")
        call_request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "process_pdf_url",
                "arguments": {
                    "url": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
                    "extract_images": False
                }
            }
        }
        
        print("Processing PDF (this may take a moment)...")
        response = send_request(call_request)
        if "result" in response:
            content = response['result']['content'][0]['text']
            print(f"✓ PDF processed successfully!")
            print(f"First 200 chars of response:\n{content[:200]}...")
        else:
            print(f"✗ Tool call failed: {response}")
            return False
        print()
        
        print("=" * 60)
        print("✓ PHASE 2B COMPLETE - MCP Protocol Working!")
        print("=" * 60)
        print()
        print("Next: Phase 3B - Configure VS Code to use this MCP server")
        return True
        
    except Exception as e:
        print(f"✗ Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False
        
    finally:
        # Cleanup
        process.terminate()
        process.wait()


if __name__ == "__main__":
    print()
    print("TESTING MCP PROTOCOL IMPLEMENTATION")
    print("Make sure the FastAPI PDF server is running:")
    print("  python app.py")
    print()
    input("Press Enter when server is ready...")
    print()
    
    success = test_mcp_protocol()
    
    if not success:
        print()
        print("Some tests failed. Please fix issues before continuing.")
        sys.exit(1)
