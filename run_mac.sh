#!/bin/bash

# Generic Excel File Merger - Mac Launcher
# This script provides a user-friendly way to launch the application on macOS.

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

# Print banner
echo "============================================================"
echo "    Generic Excel File Merger - macOS Launcher"
echo "============================================================"
echo ""
echo "Features:"
echo "  ✓ Merge any Excel files into one CSV"
echo "  ✓ Smart column detection and compatibility analysis"
echo "  ✓ Primary key selection with intelligent recommendations"
echo "  ✓ String capitalization and decimal-to-integer conversion"
echo "  ✓ Automatic multi-sheet support"
echo "  ✓ Handle large files (up to 500MB each)"
echo "  ✓ Simple web interface"
echo ""
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is not installed or not in PATH"
    echo ""
    echo "Please install Python 3.8+ from: https://python.org"
    echo "Or use Homebrew: brew install python"
    echo ""
    read -p "Press Enter to exit..."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2>/dev/null)
if [ $? -ne 0 ]; then
    print_error "Failed to get Python version"
    exit 1
fi

print_status "Python $PYTHON_VERSION found"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    print_info "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        print_error "Failed to create virtual environment"
        read -p "Press Enter to exit..."
        exit 1
    fi
    print_status "Virtual environment created successfully!"
else
    print_status "Virtual environment found"
fi

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate

# Install/upgrade required packages
print_info "Installing required packages..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    print_error "Failed to install required packages"
    read -p "Press Enter to exit..."
    exit 1
fi

print_status "Packages installed successfully!"
echo ""

# Launch the web application
echo "============================================================"
echo "    Starting Generic Excel File Merger..."
echo "============================================================"
echo ""
print_info "The application will open in your default web browser."
print_info "If it doesn't open automatically, go to: http://localhost:5000"
echo ""
print_warning "Press Ctrl+C to stop the server"
echo "============================================================"
echo ""

# Wait a moment for user to read
sleep 2

# Try to open browser automatically
if command -v open &> /dev/null; then
    (sleep 3 && open "http://localhost:5000") &
fi

# Launch the application
python3 web_merger.py
