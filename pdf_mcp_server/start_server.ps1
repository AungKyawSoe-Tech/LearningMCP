# Start the PDF MCP Server (PowerShell)

cd $PSScriptRoot

# Check if venv exists
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..."
    python -m venv venv
}

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install requirements if needed
Write-Host "Checking dependencies..."
pip install -q -r requirements.txt

# Start the server
Write-Host "Starting PDF MCP Server on http://localhost:9001..."
python app.py
