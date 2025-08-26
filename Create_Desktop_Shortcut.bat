@echo off
title Create Desktop Shortcut
color 0A

echo ============================================================
echo    Creating Desktop Shortcut for Generic Excel File Merger
echo ============================================================
echo.

REM Get the current directory
set "CURRENT_DIR=%~dp0"
set "CURRENT_DIR=%CURRENT_DIR:~0,-1%"

REM Get the desktop path
for /f "tokens=2*" %%a in ('reg query "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders" /v Desktop 2^>nul') do set "DESKTOP=%%b"

if "%DESKTOP%"=="" (
    echo ERROR: Could not find desktop path
    echo Please create shortcut manually
    pause
    exit /b 1
)

echo Current directory: %CURRENT_DIR%
echo Desktop path: %DESKTOP%
echo.

REM Create the shortcut
echo Creating desktop shortcut...
echo @echo off > "%DESKTOP%\Generic Excel File Merger.bat"
echo title Generic Excel File Merger >> "%DESKTOP%\Generic Excel File Merger.bat"
echo color 0A >> "%DESKTOP%\Generic Excel File Merger.bat"
echo echo Starting Generic Excel File Merger... >> "%DESKTOP%\Generic Excel File Merger.bat"
echo echo. >> "%DESKTOP%\Generic Excel File Merger.bat"
echo cd /d "%CURRENT_DIR%" >> "%DESKTOP%\Generic Excel File Merger.bat"
echo if exist "launch_windows.py" ( >> "%DESKTOP%\Generic Excel File Merger.bat"
echo     python launch_windows.py >> "%DESKTOP%\Generic Excel File Merger.bat"
echo ) else ( >> "%DESKTOP%\Generic Excel File Merger.bat"
echo     echo ERROR: launch_windows.py not found! >> "%DESKTOP%\Generic Excel File Merger.bat"
echo     echo Please ensure all files are in the original folder. >> "%DESKTOP%\Generic Excel File Merger.bat"
echo     pause >> "%DESKTOP%\Generic Excel File Merger.bat"
echo ) >> "%DESKTOP%\Generic Excel File Merger.bat"

if exist "%DESKTOP%\Generic Excel File Merger.bat" (
    echo ✅ Desktop shortcut created successfully!
    echo.
    echo You can now:
    echo   1. Double-click the shortcut on your desktop
    echo   2. Or use the original START_APPLICATION.bat
    echo.
    echo Note: Keep all original files in: %CURRENT_DIR%
) else (
    echo ❌ Failed to create desktop shortcut
    echo Please create it manually
)

echo.
echo Press any key to exit...
pause >nul
