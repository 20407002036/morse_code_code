#!/bin/bash

# Morse Code Application Startup Script

echo "🔊 Morse Code Audio Generator"
echo "============================="

# Check if Python dependencies are installed
echo "Checking Python dependencies..."
if ! python -c "import flask, flask_cors, pydub" 2>/dev/null; then
    echo "❌ Missing Python dependencies. Installing..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install Python dependencies"
        exit 1
    fi
fi

# Check if Node.js dependencies are installed
echo "Checking Node.js dependencies..."
if [ ! -d "UI/node_modules" ]; then
    echo "❌ Missing Node.js dependencies. Installing..."
    cd UI
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install Node.js dependencies"
        exit 1
    fi
    cd ..
fi

echo "✅ All dependencies installed"
echo ""

# Function to start backend
start_backend() {
    echo "🚀 Starting Flask backend server..."
    python app.py &
    BACKEND_PID=$!
    echo "Backend PID: $BACKEND_PID"
}

# Function to start frontend
start_frontend() {
    echo "🚀 Starting React frontend server..."
    cd UI
    npm start &
    FRONTEND_PID=$!
    cd ..
    echo "Frontend PID: $FRONTEND_PID"
}

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down servers..."
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null
        echo "Backend server stopped"
    fi
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null
        echo "Frontend server stopped"
    fi
    exit 0
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Start both servers
start_backend
sleep 3  # Give backend time to start
start_frontend

echo ""
echo "🌐 Application starting..."
echo "📡 Backend:  http://localhost:5000"
echo "🖥️  Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for both processes
wait