#!/bin/bash

# College Event Management System - Setup Script

echo "=============================================="
echo "College Event Management System - Setup"
echo "=============================================="
echo ""

# Check Python version
echo "1. Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "   ✓ $PYTHON_VERSION found"
else
    echo "   ✗ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

# Check pip
echo ""
echo "2. Checking pip installation..."
if command -v pip3 &> /dev/null; then
    PIP_VERSION=$(pip3 --version)
    echo "   ✓ $PIP_VERSION found"
else
    echo "   ✗ pip3 not found. Please install pip."
    exit 1
fi

# Create virtual environment
echo ""
echo "3. Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "   ✓ Virtual environment created"
else
    echo "   ✓ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "4. Activating virtual environment..."
source venv/bin/activate
echo "   ✓ Virtual environment activated"

# Install dependencies
echo ""
echo "5. Installing dependencies..."
pip install -q -r requirements.txt
if [ $? -eq 0 ]; then
    echo "   ✓ Dependencies installed successfully"
else
    echo "   ✗ Failed to install dependencies"
    exit 1
fi

# Initialize database
echo ""
echo "6. Initializing database..."
python3 test_setup.py
if [ $? -eq 0 ]; then
    echo "   ✓ Database initialized successfully"
else
    echo "   ✗ Failed to initialize database"
    exit 1
fi

echo ""
echo "=============================================="
echo "✓ Setup completed successfully!"
echo "=============================================="
echo ""
echo "To start the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run the application: python app.py"
echo "  3. Open browser: http://localhost:5000"
echo ""
echo "Default credentials:"
echo "  Admin - Username: admin, Password: admin123"
echo "  Student - Username: student1, Password: student123"
echo "  Organizer - Username: organizer1, Password: organizer123"
echo "=============================================="
