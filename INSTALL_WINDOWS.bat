@echo off
title Generic Excel File Merger - Windows Installer
color 0A

echo ============================================================
echo    Generic Excel File Merger - Windows Installer
echo ============================================================
echo.
echo This installer will set up the Generic Excel File Merger
echo application on your Windows system.
echo.
echo Features:
echo   - Merge any Excel files into one CSV
echo   - Smart column detection and compatibility analysis
echo   - Primary key selection with intelligent recommendations
echo   - Automatic multi-sheet support
echo   - Handle large files (up to 500MB each)
echo.
echo ============================================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Running with administrator privileges
) else (
    echo ⚠️  Not running as administrator
    echo    Some features may require admin rights
    echo.
)

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8+ from: https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    echo After installing Python, run this installer again.
    echo.
    pause
    exit /b 1
)

echo ✅ Python found!
python --version
echo.

REM Check Python version
for /f "tokens=2" %%i in ('python -c "import sys; print(sys.version.split()[0])"') do set PYTHON_VERSION=%%i
echo Python version: %PYTHON_VERSION%
echo.

REM Create virtual environment
echo 📦 Setting up Python environment...
if exist "venv" (
    echo ✅ Virtual environment already exists
) else (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        echo Please check your Python installation
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created successfully!
)

echo.

REM Activate virtual environment and install packages
echo 📥 Installing required packages...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ❌ Failed to activate virtual environment
    pause
    exit /b 1
)

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install required packages
    echo Please check your internet connection
    pause
    exit /b 1
)

echo ✅ Packages installed successfully!
echo.

REM Create desktop shortcut
echo 🖥️  Creating desktop shortcut...
call Create_Desktop_Shortcut.bat
echo.

REM Test the application
echo 🧪 Testing application...
echo Starting the application for a quick test...
echo.

REM Start the application in background
start /B python web_merger.py

REM Wait for server to start
echo Waiting for server to start...
timeout /t 5 /nobreak >nul

REM Check if server is running
curl -s http://localhost:5000 >nul 2>&1
if errorlevel 1 (
    echo ❌ Application test failed
    echo Please check the error messages above
) else (
    echo ✅ Application test successful!
    echo.
    echo 🎉 Installation completed successfully!
    echo.
    echo You can now:
    echo   1. Use the desktop shortcut to launch the application
    echo   2. Double-click START_APPLICATION.bat to run
    echo   3. Run launch_windows.py directly
    echo.
    echo The application will open in your web browser at:
    echo   http://localhost:5000
    echo.
    echo Press any key to stop the test server and exit...
    pause >nul
)

REM Stop the test server
taskkill /f /im python.exe >nul 2>&1

echo.
echo Installation complete! 🎉
echo.
echo Press any key to exit...
pause >nul
