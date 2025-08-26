@echo off
title Generic Excel File Merger
color 0A

echo Starting Generic Excel File Merger...
echo.

REM Check if Python launcher exists
if exist "launch_windows.py" (
    python launch_windows.py
) else (
    echo ERROR: launch_windows.py not found!
    echo Please ensure all files are in the same folder.
    pause
)
