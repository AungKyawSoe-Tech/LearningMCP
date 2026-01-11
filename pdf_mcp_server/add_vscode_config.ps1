# Add MCP Configuration to VS Code Settings
# This script adds the PDF MCP server configuration to your VS Code settings

$settingsPath = "$env:APPDATA\Code\User\settings.json"

Write-Host "VS Code Settings Configuration Helper"
Write-Host "=" * 60
Write-Host ""

if (-not (Test-Path $settingsPath)) {
    Write-Host "ERROR: VS Code settings.json not found at:"
    Write-Host $settingsPath
    Write-Host ""
    Write-Host "Please create the file first or run VS Code at least once."
    exit 1
}

Write-Host "Found settings.json at:"
Write-Host $settingsPath
Write-Host ""

# Read current settings
$settingsContent = Get-Content $settingsPath -Raw
$settings = $settingsContent | ConvertFrom-Json

Write-Host "Current settings loaded."
Write-Host ""

# Prepare MCP configuration
$mcpServerPath = "c:\\CoPilot_Cli\\LearningMCP\\pdf_mcp_server\\mcp_server.py"

$mcpConfig = @{
    "pdf-processor" = @{
        "command" = "python"
        "args" = @($mcpServerPath)
    }
}

# Check if github.copilot.advanced already exists
if (-not $settings.PSObject.Properties["github.copilot.advanced"]) {
    Write-Host "Adding github.copilot.advanced section..."
    $settings | Add-Member -NotePropertyName "github.copilot.advanced" -NotePropertyValue @{} -Force
}

# Add MCP configuration
Write-Host "Adding MCP server configuration..."
$settings."github.copilot.advanced" | Add-Member -NotePropertyName "mcp" -NotePropertyValue @{
    "servers" = $mcpConfig
} -Force

# Backup original file
$backupPath = "$settingsPath.backup"
Copy-Item $settingsPath $backupPath
Write-Host "Backup created at: $backupPath"
Write-Host ""

# Save updated settings
$settings | ConvertTo-Json -Depth 10 | Set-Content $settingsPath

Write-Host "✓ MCP configuration added successfully!"
Write-Host ""
Write-Host "Configuration added:"
Write-Host "  Server name: pdf-processor"
Write-Host "  Server path: $mcpServerPath"
Write-Host ""
Write-Host "Next steps:"
Write-Host "1. Restart VS Code"
Write-Host "2. Make sure the PDF server is running: python app.py"
Write-Host "3. Test by asking Copilot to read a PDF URL"
Write-Host ""
Write-Host "=" * 60
