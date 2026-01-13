#!/usr/bin/env pwsh
# Deploy MCP Gateway Stack (Windows PowerShell)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host ""
Write-Host "======================================" -ForegroundColor Cyan
Write-Host "  MCP Gateway Stack - Deployment" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

# Check if .env exists
if (-not (Test-Path .env)) {
    Write-Host "Warning: .env file not found" -ForegroundColor Yellow
    Write-Host "Creating from template..." -ForegroundColor Yellow
    Copy-Item .env.example .env
    Write-Host ""
    Write-Host "Please edit .env with your API credentials before deploying" -ForegroundColor Red
    Write-Host "Run: notepad .env" -ForegroundColor Yellow
    exit 1
}

Write-Host "Starting MCP Gateway Stack..." -ForegroundColor Yellow
docker-compose up -d

Write-Host ""
Write-Host "Waiting for services to start..." -ForegroundColor Gray
Start-Sleep -Seconds 5

# Check health
Write-Host ""
Write-Host "Checking health status..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8080/health" -Method Get
    Write-Host "✓ Gateway is responding" -ForegroundColor Green
} catch {
    Write-Host "⚠ Gateway not responding yet (may still be starting)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "======================================" -ForegroundColor Green
Write-Host "  Deployment complete!" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Green
Write-Host ""
Write-Host "Services:" -ForegroundColor Cyan
Write-Host "  Gateway:    http://localhost:8080" -ForegroundColor White
Write-Host "  PDF MCP:    http://localhost:9001" -ForegroundColor White
Write-Host "  Plane MCP:  http://localhost:9002" -ForegroundColor White
Write-Host "  BookStack:  http://localhost:9003" -ForegroundColor White
Write-Host ""
Write-Host "Test health:" -ForegroundColor Cyan
Write-Host "  curl http://localhost:8080/health" -ForegroundColor White
Write-Host ""
Write-Host "View logs:" -ForegroundColor Cyan
Write-Host "  docker-compose logs -f" -ForegroundColor White
Write-Host ""
Write-Host "Stop stack:" -ForegroundColor Cyan
Write-Host "  .\stop.ps1" -ForegroundColor White
Write-Host ""
