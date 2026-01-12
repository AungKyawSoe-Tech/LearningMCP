#!/usr/bin/env pwsh
# Start Plane MCP Server

Write-Host "Starting Plane MCP Server..." -ForegroundColor Cyan

# Check if venv exists
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
}

# Activate venv and install dependencies
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1

Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install -q -r requirements.txt

# Load environment variables
if (Test-Path ".env") {
    Write-Host "Loading environment variables from .env..." -ForegroundColor Yellow
    Get-Content .env | ForEach-Object {
        if ($_ -match '^([^=]+)=(.*)$') {
            [Environment]::SetEnvironmentVariable($matches[1], $matches[2], "Process")
        }
    }
}

# Start server
Write-Host "`nStarting Plane MCP Server on port 9002..." -ForegroundColor Green
Write-Host "Press Ctrl+C to stop" -ForegroundColor Gray
python -m src.plane_mcp_server.app
