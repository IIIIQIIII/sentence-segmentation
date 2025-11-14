#!/bin/bash
# Activation script for sentence-segmentation project
# Usage: source activate.sh

# Get the directory of this script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Check if virtual environment exists
if [ ! -d "$SCRIPT_DIR/.venv" ]; then
    echo "Error: Virtual environment not found at $SCRIPT_DIR/.venv"
    echo "Please create it first with: uv venv"
    return 1 2>/dev/null || exit 1
fi

# Activate the virtual environment
source "$SCRIPT_DIR/.venv/bin/activate"

# Set PYTHONPATH to include src directory
export PYTHONPATH="$SCRIPT_DIR/src:$PYTHONPATH"

# Load .env file if it exists
if [ -f "$SCRIPT_DIR/.env" ]; then
    set -a
    source "$SCRIPT_DIR/.env"
    set +a
fi

echo "✓ Virtual environment activated"
echo "✓ PYTHONPATH set to: $PYTHONPATH"
echo ""
echo "Project: sentence-segmentation"
echo "Python: $(which python)"
echo "Version: $(python --version)"
echo ""
echo "To deactivate, run: deactivate"
