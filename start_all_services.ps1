# Start All MCP Services

Write-Host "`n=== Starting MCP Gateway Stack ===" -ForegroundColor Cyan

# Start Plane MCP Server
Write-Host "`n1. Starting Plane MCP Server (port 9002)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", `
    "cd 'c:\CoPilot_Cli\LearningMCP\plane_mcp_server' ; .\venv\Scripts\Activate.ps1 ; python -m src.plane_mcp_server.app"

# Start BookStack MCP Server
Write-Host "2. Starting BookStack MCP Server (port 9003)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", `
    "cd 'c:\CoPilot_Cli\LearningMCP\bookstack_mcp_server' ; .\venv\Scripts\Activate.ps1 ; python -m src.bookstack_mcp_server.app"

# Start PDF MCP Server (if exists)
if (Test-Path "c:\CoPilot_Cli\LearningMCP\pdf_mcp_server") {
    Write-Host "3. Starting PDF MCP Server (port 9001)..." -ForegroundColor Yellow
    Start-Process powershell -ArgumentList "-NoExit", "-Command", `
        "cd 'c:\CoPilot_Cli\LearningMCP\pdf_mcp_server' ; .\start_server.ps1"
}

# Wait for services to start
Write-Host "`nWaiting for services to start..." -ForegroundColor Gray
Start-Sleep -Seconds 5

# Test services
Write-Host "`n=== Testing Services ===" -ForegroundColor Cyan

Write-Host "`nPlane MCP: " -NoNewline
try {
    $plane = Invoke-RestMethod -Uri "http://localhost:9002/" -Method Get
    Write-Host "✓ Running" -ForegroundColor Green
} catch {
    Write-Host "✗ Not responding" -ForegroundColor Red
}

Write-Host "BookStack MCP: " -NoNewline
try {
    $bookstack = Invoke-RestMethod -Uri "http://localhost:9003/" -Method Get
    Write-Host "✓ Running" -ForegroundColor Green
} catch {
    Write-Host "✗ Not responding" -ForegroundColor Red
}

Write-Host "PDF MCP: " -NoNewline
try {
    $pdf = Invoke-RestMethod -Uri "http://localhost:9001/" -Method Get
    Write-Host "✓ Running" -ForegroundColor Green
} catch {
    Write-Host "✗ Not responding" -ForegroundColor Red
}

# Start Gateway (Windows native - not WSL)
Write-Host "`n4. To start the Gateway:" -ForegroundColor Yellow
Write-Host "   Run in WSL: wsl bash -c 'cd /mnt/c/CoPilot_Cli/LearningMCP && ./build/mcp_server'" -ForegroundColor Gray
Write-Host "   Or compile for Windows and run natively" -ForegroundColor Gray

Write-Host "`n=== Stack Started ===" -ForegroundColor Green
Write-Host "Services are running in separate PowerShell windows" -ForegroundColor Gray
Write-Host "Close those windows to stop services" -ForegroundColor Gray
