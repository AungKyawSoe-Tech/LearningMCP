#!/usr/bin/env pwsh
# Stop MCP Gateway Stack (Windows PowerShell)

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host ""
Write-Host "Stopping MCP Gateway Stack..." -ForegroundColor Yellow
docker-compose down

Write-Host ""
Write-Host "Stack stopped successfully" -ForegroundColor Green
Write-Host ""
Write-Host "To start again: .\deploy.ps1" -ForegroundColor Cyan
Write-Host "To remove all data: docker-compose down -v" -ForegroundColor Gray
Write-Host ""
