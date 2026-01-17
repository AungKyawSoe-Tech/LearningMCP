#!/bin/bash
# Script to set up Python venv and install dependencies in WSL for AI Stock Trading GUI
set -e
cd "$(dirname "$0")"

# Create venv if not exists
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi

# Activate venv and install packages
source .venv/bin/activate
pip install --upgrade pip
pip install pyqt5 matplotlib pandas requests

echo "\nWSL venv setup complete. To activate:"
echo "source .venv/bin/activate"
echo "To run the GUI: python gui_app/main.py"
