#!/bin/bash

# Blackjack Trainer Startup Script

echo "🃏 Starting Blackjack Trainer..."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Run the application
echo "Starting Flask server..."
echo "Access the app at: http://127.0.0.1:5000"
python3 app.py
