#!/usr/bin/env pwsh
# Quick test of deployed MCP Gateway Stack

Write-Host "`n=== MCP Gateway Stack - Quick Test ===" -ForegroundColor Cyan

$baseUrl = "http://localhost:8080"
$allPassed = $true

# Test 1: Gateway Health
Write-Host "`n1. Testing Gateway Health..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "$baseUrl/health" -Method Get -TimeoutSec 5
    Write-Host "   ✓ Gateway responding" -ForegroundColor Green
    Write-Host "   Status: $($health.status)" -ForegroundColor Gray
    
    foreach ($service in $health.services.PSObject.Properties) {
        $status = $service.Value.status
        $color = if ($status -eq "up") { "Green" } else { "Red" }
        Write-Host "   - $($service.Name): $status" -ForegroundColor $color
    }
} catch {
    Write-Host "   ✗ Gateway not responding" -ForegroundColor Red
    Write-Host "   Error: $_" -ForegroundColor Gray
    $allPassed = $false
}

# Test 2: PDF MCP Direct
Write-Host "`n2. Testing PDF MCP (direct)..." -ForegroundColor Yellow
try {
    $pdf = Invoke-RestMethod -Uri "http://localhost:9001/" -Method Get -TimeoutSec 5
    Write-Host "   ✓ PDF MCP responding" -ForegroundColor Green
    Write-Host "   Version: $($pdf.version)" -ForegroundColor Gray
} catch {
    Write-Host "   ✗ PDF MCP not responding" -ForegroundColor Red
    $allPassed = $false
}

# Test 3: Plane MCP Direct
Write-Host "`n3. Testing Plane MCP (direct)..." -ForegroundColor Yellow
try {
    $plane = Invoke-RestMethod -Uri "http://localhost:9002/" -Method Get -TimeoutSec 5
    Write-Host "   ✓ Plane MCP responding" -ForegroundColor Green
    Write-Host "   Configured: $($plane.plane_configured)" -ForegroundColor Gray
} catch {
    Write-Host "   ✗ Plane MCP not responding" -ForegroundColor Red
    $allPassed = $false
}

# Test 4: BookStack MCP Direct
Write-Host "`n4. Testing BookStack MCP (direct)..." -ForegroundColor Yellow
try {
    $bookstack = Invoke-RestMethod -Uri "http://localhost:9003/" -Method Get -TimeoutSec 5
    Write-Host "   ✓ BookStack MCP responding" -ForegroundColor Green
    Write-Host "   Configured: $($bookstack.bookstack_configured)" -ForegroundColor Gray
} catch {
    Write-Host "   ✗ BookStack MCP not responding" -ForegroundColor Red
    $allPassed = $false
}

# Test 5: Gateway Routing (PDF)
Write-Host "`n5. Testing Gateway Routing (PDF via Gateway)..." -ForegroundColor Yellow
try {
    $body = @{
        url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
    } | ConvertTo-Json
    
    $result = Invoke-RestMethod -Uri "$baseUrl/mcp/pdf/url" `
        -Method Post `
        -ContentType "application/json" `
        -Body $body `
        -TimeoutSec 30
    
    Write-Host "   ✓ PDF processing via gateway works" -ForegroundColor Green
    Write-Host "   Pages: $($result.metadata.pages)" -ForegroundColor Gray
} catch {
    Write-Host "   ✗ Gateway routing failed" -ForegroundColor Red
    Write-Host "   Error: $_" -ForegroundColor Gray
    $allPassed = $false
}

# Summary
Write-Host "`n========================================" -ForegroundColor Cyan
if ($allPassed) {
    Write-Host "  All tests passed! ✓" -ForegroundColor Green
} else {
    Write-Host "  Some tests failed" -ForegroundColor Yellow
    Write-Host "  Check logs: docker-compose logs -f" -ForegroundColor Gray
}
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
