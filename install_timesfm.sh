#!/bin/bash
# Install TimesFM and all dependencies for deployment (Linux/WSL)
# Usage: ./install_timesfm.sh

set -e

# Activate venv if not already active
dirname=$(dirname "$0")
cd "$dirname"
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
source .venv/bin/activate

# Upgrade pip and install uv if not present
pip install --upgrade pip
pip install uv || true

# Install TimesFM and torch dependencies (editable mode)
cd timesfm
uv pip install -e .[torch]
cd ..

# Install FastAPI, Uvicorn, and other server dependencies
pip install fastapi uvicorn pandas requests

echo "TimesFM and all dependencies installed."
