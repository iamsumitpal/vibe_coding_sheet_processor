@echo off
title Generic Excel File Merger - Windows Launcher
color 0A

echo ============================================================
echo    Generic Excel File Merger - Windows Launcher
echo ============================================================
echo.
echo This will launch the web-based generic Excel file merger application.
echo.
echo Features:
echo   - Merge any Excel files into one CSV
echo   - Smart column detection and compatibility analysis
echo   - Primary key selection with intelligent recommendations
echo   - Automatic multi-sheet support
echo   - Handle large files (up to 500MB each)
echo   - Simple web interface
echo.
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8+ from: https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Python found! Checking version...
python --version
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Install/upgrade required packages
echo Installing required packages...
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install required packages
    pause
    exit /b 1
)

echo.
echo ============================================================
echo    Starting XLSX Merger Application...
echo ============================================================
echo.
echo The application will open in your default web browser.
echo If it doesn't open automatically, go to: http://localhost:5000
echo.
echo Press Ctrl+C in this window to stop the server
echo.
echo ============================================================
echo.

REM Launch the web application
python web_merger.py

echo.
echo Application stopped. Press any key to exit...
pause >nul
