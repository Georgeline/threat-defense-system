#!/bin/bash

echo "================================================"
echo "  AI Threat Defense System - Auto Setup"
echo "================================================"

# Step 1: Check Python
echo ""
echo "[1/5] Checking Python installation..."
python3 --version || { echo "Python3 not found. Please install Python 3.10+"; exit 1; }

# Step 2: Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Step 3: Install requirements
echo ""
echo "[3/5] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Step 4: Check Ollama
echo ""
echo "[4/5] Checking Ollama..."
if command -v ollama &> /dev/null; then
    echo "Ollama found. Pulling llama3.2:1b model..."
    ollama pull llama3.2:1b
else
    echo "Ollama not found. Please install it from https://ollama.com"
    echo "Then run: ollama pull llama3.2:1b"
fi

# Step 5: Create .env if it doesn't exist
echo ""
echo "[5/5] Setting up environment file..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo ".env file created from .env.example"
    echo "Please edit .env and add your API keys if using OpenAI or Anthropic"
else
    echo ".env already exists, skipping..."
fi

echo ""
echo "================================================"
echo "  Setup Complete!"
echo "  Run the system with: ./run.sh"
echo "================================================"