# Test MCP Gateway End-to-End

Write-Host "`n=== MCP Gateway Test ===" -ForegroundColor Cyan

# Test 1: Gateway Health Check
Write-Host "`n1. Testing Gateway Health..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:8080/health" -Method Get
    Write-Host "Gateway Status: " -NoNewline
    Write-Host $health.status -ForegroundColor Green
    
    Write-Host "`nServices:" -ForegroundColor Cyan
    foreach ($service in $health.services.PSObject.Properties) {
        $name = $service.Name
        $status = $service.Value.status
        $color = if ($status -eq "up") { "Green" } else { "Red" }
        Write-Host "  - $name : " -NoNewline
        Write-Host $status -ForegroundColor $color
    }
} catch {
    Write-Host "Failed: $_" -ForegroundColor Red
    exit 1
}

# Test 2: PDF Service via Gateway (if PDF is up)
if ($health.services.pdf.status -eq "up") {
    Write-Host "`n2. Testing PDF Service via Gateway..." -ForegroundColor Yellow
    
    $body = @{
        url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    } | ConvertTo-Json
    
    try {
        $response = Invoke-RestMethod -Uri "http://localhost:8080/mcp/pdf/url" `
            -Method Post `
            -ContentType "application/json" `
            -Body $body
        
        Write-Host "PDF processed successfully!" -ForegroundColor Green
        Write-Host "Pages: $($response.metadata.pages)" -ForegroundColor Cyan
        Write-Host "File size: $($response.metadata.file_size) bytes" -ForegroundColor Cyan
        Write-Host "Text preview: $($response.text.Substring(0, [Math]::Min(100, $response.text.Length)))..." -ForegroundColor Gray
    } catch {
        Write-Host "Failed: $_" -ForegroundColor Red
    }
} else {
    Write-Host "`n2. Skipping PDF test (service not running)" -ForegroundColor Yellow
}

Write-Host "`n=== Tests Complete ===" -ForegroundColor Green
