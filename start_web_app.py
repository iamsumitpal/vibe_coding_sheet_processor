#!/usr/bin/env python3
"""
Simple launcher for the web-based XLSX Merger application.
This script will automatically set up the environment and launch the web app.
"""

import os
import sys
import subprocess
import platform
import webbrowser
import time

def main():
    """Main launcher function."""
    print("=" * 60)
    print("XLSX to CSV Merger - Web Application")
    print("=" * 60)
    
    # Check if we're in a virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("Setting up virtual environment...")
        
        # Create virtual environment if it doesn't exist
        if not os.path.exists('venv'):
            print("Creating virtual environment...")
            subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)
        
        # Determine the correct Python executable based on OS
        if platform.system() == "Windows":
            python_exe = os.path.join('venv', 'Scripts', 'python.exe')
        else:
            python_exe = os.path.join('venv', 'bin', 'python')
        
        # Install requirements
        print("Installing required packages...")
        try:
            subprocess.run([python_exe, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
            print("✓ Packages installed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"✗ Error installing packages: {e}")
            print("Please check your Python installation and try again.")
            input("Press Enter to exit...")
            return
        
        # Launch the web application
        print("\nLaunching web application...")
        print("The application will open in your default web browser.")
        print("If it doesn't open automatically, go to: http://localhost:5000")
        print("\nPress Ctrl+C to stop the server")
        
        try:
            # Wait a moment for the server to start
            time.sleep(2)
            webbrowser.open('http://localhost:5000')
            subprocess.run([python_exe, 'web_merger.py'], check=True)
        except subprocess.CalledProcessError as e:
            print(f"✗ Error launching application: {e}")
            input("Press Enter to exit...")
            return
        except KeyboardInterrupt:
            print("\nServer stopped by user.")
    else:
        # Already in virtual environment, just launch
        print("Virtual environment detected. Launching web application...")
        print("The application will open in your default web browser.")
        print("If it doesn't open automatically, go to: http://localhost:5000")
        print("\nPress Ctrl+C to stop the server")
        
        try:
            # Wait a moment for the server to start
            time.sleep(2)
            webbrowser.open('http://localhost:5000')
            import web_merger
            web_merger.app.run(host='0.0.0.0', port=5000, debug=False)
        except Exception as e:
            print(f"✗ Error: {e}")
            input("Press Enter to exit...")

if __name__ == "__main__":
    main()
