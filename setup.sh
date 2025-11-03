#!/bin/bash

echo "🚀 Setting up DB2L AI Agent API"
echo "================================"

# Check if Python 3.13 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
python -m pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

echo "✅ Setup complete!"
echo ""
echo "To run the API:"
echo "  source .venv/bin/activate"
echo "  python api.py"
echo ""
echo "To test the API:"
echo "  python test_api.py"