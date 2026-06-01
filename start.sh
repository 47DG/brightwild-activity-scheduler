#!/bin/bash

echo "🌊 Starting Brightwild Activity Scheduler..."

# Install dependencies if needed
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

echo "🚀 Launching scheduler on http://localhost:5000"
echo "Press Ctrl+C to stop the server"

python3 app.py