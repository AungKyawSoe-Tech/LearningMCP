# Quick Start: Build and Test MCP Gateway

## Prerequisites Check

### Windows (Visual Studio)

```powershell
# Check if Visual Studio is installed
where cl

# Check if CMake is installed
where cmake

# If missing, install:
# - Visual Studio 2019/2022 with C++ workload
# - CMake from https://cmake.org/download/
```

### Dependencies

You need `libcurl` and `nlohmann-json`. The easiest way on Windows:

```powershell
# Install vcpkg
git clone https://github.com/Microsoft/vcpkg.git
cd vcpkg
.\bootstrap-vcpkg.bat

# Install dependencies
.\vcpkg install curl:x64-windows
.\vcpkg install nlohmann-json:x64-windows
.\vcpkg install cpp-httplib:x64-windows

# Integrate with Visual Studio
.\vcpkg integrate install
```

## Build Steps

### Step 1: Create Build Directory

```powershell
cd c:\CoPilot_Cli\LearningMCP
mkdir build
cd build
```

### Step 2: Configure with CMake

```powershell
# If using vcpkg
cmake .. -DCMAKE_TOOLCHAIN_FILE=C:/path/to/vcpkg/scripts/buildsystems/vcpkg.cmake

# Or if dependencies are in system path
cmake ..
```

Expected output:
```
-- The CXX compiler identification is MSVC 19.29.30133.0
-- Detecting CXX compiler ABI info
-- Detecting CXX compiler ABI info - done
-- Check for working CXX compiler: ... - works
-- Configuring done
-- Generating done
-- Build files written to: c:/CoPilot_Cli/LearningMCP/build
```

### Step 3: Build

```powershell
cmake --build . --config Release
```

Or with Visual Studio:
```powershell
# Open the generated solution
start mcp_server.sln
# Press Ctrl+Shift+B to build
```

Expected output:
```
Microsoft (R) Build Engine version 16.11.2+f32259642
Building...
  main.cpp
  config.cpp
  tcp_server.cpp
  coap_server.cpp
  mcp_server.vcxproj -> c:\CoPilot_Cli\LearningMCP\build\Release\mcp_server.exe
```

## Testing

### Test 1: Start Gateway Alone

```powershell
cd c:\CoPilot_Cli\LearningMCP\build\Release
.\mcp_server.exe
```

Expected output:
```
Starting MCP Gateway...
Configuration loaded successfully
HTTP Port: 8080
TCP Port: 5000
CoAP Port: 5683
Loaded 3 MCP services
Loaded MCP service: pdf at http://localhost:9001
Loaded MCP service: plane at http://localhost:9002
Loaded MCP service: bookstack at http://localhost:9003
MCP Gateway listening on port 8080
```

### Test 2: Health Check (Gateway Only)

Open a new terminal:

```powershell
curl http://localhost:8080/health
```

Expected output (all services down since they're not running):
```json
{
  "status": "degraded",
  "services": {
    "pdf": {
      "url": "http://localhost:9001",
      "status": "down",
      "error": "Connection refused"
    },
    "plane": {
      "url": "http://localhost:9002",
      "status": "disabled"
    },
    "bookstack": {
      "url": "http://localhost:9003",
      "status": "disabled"
    }
  }
}
```

### Test 3: Full Stack (Gateway + PDF Service)

**Terminal 1 - Start PDF MCP Server:**

```powershell
cd c:\CoPilot_Cli\LearningMCP\pdf_mcp_server
python app.py
```

Expected:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:9001
```

**Terminal 2 - Start Gateway:**

```powershell
cd c:\CoPilot_Cli\LearningMCP\build\Release
.\mcp_server.exe
```

**Terminal 3 - Test Routing:**

```powershell
# Test health (should show pdf as "up")
curl http://localhost:8080/health

# Test PDF upload via gateway
curl -X POST http://localhost:8080/mcp/pdf/url `
  -H "Content-Type: application/json" `
  -d '{"url": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"}'
```

Expected response:
```json
{
  "status": "success",
  "text": "Dummy PDF file...",
  "metadata": {
    "pages": 1,
    "file_size": 13264
  }
}
```

## Troubleshooting

### Error: "config.json not found"

**Solution:** Copy config.json to build directory:

```powershell
cd c:\CoPilot_Cli\LearningMCP\build\Release
copy ..\..\config.json .
```

Or run from project root:
```powershell
cd c:\CoPilot_Cli\LearningMCP
.\build\Release\mcp_server.exe
```

### Error: "curl/curl.h: No such file"

**Solution:** Install curl via vcpkg:

```powershell
cd C:\path\to\vcpkg
.\vcpkg install curl:x64-windows
.\vcpkg integrate install

# Rebuild with toolchain file
cd c:\CoPilot_Cli\LearningMCP\build
cmake .. -DCMAKE_TOOLCHAIN_FILE=C:/path/to/vcpkg/scripts/buildsystems/vcpkg.cmake
cmake --build . --config Release
```

### Error: "httplib.h: No such file"

**Solution:** The httplib header is already in `build/src/httplib.h`. If missing:

```powershell
# Download single-header library
cd c:\CoPilot_Cli\LearningMCP\build\src
curl -O https://raw.githubusercontent.com/yhirose/cpp-httplib/master/httplib.h
```

### Error: Port 8080 already in use

**Solution:** Find and kill process:

```powershell
netstat -ano | findstr :8080
taskkill /PID <process_id> /F
```

Or change port in config.json:
```json
{
  "http_port": 8888,
  ...
}
```

### Error: "nlohmann/json.hpp: No such file"

**Solution:** CMake should fetch it automatically. If not:

```powershell
cd c:\CoPilot_Cli\LearningMCP
rmdir /s /q build
mkdir build
cd build
cmake ..
cmake --build . --config Release
```

## Verification Checklist

- [ ] Gateway starts without errors
- [ ] `/health` endpoint responds with JSON
- [ ] PDF service shows as "up" when running
- [ ] PDF upload through gateway works
- [ ] Gateway logs requests in console
- [ ] Timeouts work correctly (try large PDF)
- [ ] Error handling works (stop PDF service, try request)

## Next Steps

Once basic testing passes:

1. **Enable Plane Service:**
   - Implement Plane MCP Server (follow `product_ideas/plane_mcp_server.md`)
   - Start Plane service on port 9002
   - Update `config.json`: `"plane": {"enabled": true}`
   - Test Plane routing

2. **Enable BookStack Service:**
   - Implement BookStack MCP Server (follow `product_ideas/bookstack_mcp_server.md`)
   - Start BookStack service on port 9003
   - Update `config.json`: `"bookstack": {"enabled": true}`
   - Test BookStack routing

3. **Integration Testing:**
   - Test cross-service workflows
   - Test concurrent requests
   - Test failure scenarios
   - Load testing with multiple clients

4. **Production Deployment:**
   - Dockerize all services
   - Set up docker-compose
   - Add authentication
   - Configure logging
   - Set up monitoring

## Quick Test Script

Save as `test_gateway.ps1`:

```powershell
# Start PDF service in background
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd c:\CoPilot_Cli\LearningMCP\pdf_mcp_server; python app.py"

# Wait for service to start
Start-Sleep -Seconds 3

# Start gateway in background
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd c:\CoPilot_Cli\LearningMCP\build\Release; .\mcp_server.exe"

# Wait for gateway to start
Start-Sleep -Seconds 2

# Test health
Write-Host "`n=== Testing Health Endpoint ===" -ForegroundColor Cyan
curl http://localhost:8080/health

# Test PDF processing
Write-Host "`n=== Testing PDF Processing ===" -ForegroundColor Cyan
curl -X POST http://localhost:8080/mcp/pdf/url `
  -H "Content-Type: application/json" `
  -d '{"url": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"}'

Write-Host "`n=== Tests Complete ===" -ForegroundColor Green
Write-Host "Press any key to stop services..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

# Cleanup (stop background processes)
Get-Process python | Where-Object {$_.MainWindowTitle -match "app.py"} | Stop-Process
Get-Process mcp_server | Stop-Process
```

Run:
```powershell
.\test_gateway.ps1
```
