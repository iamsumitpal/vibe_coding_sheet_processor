#!/usr/bin/env python3
"""
Simple startup script for the XLSX Merger application.
This script will automatically set up the environment and launch the app.
"""

import os
import sys
import subprocess
import platform

def main():
    """Main startup function."""
    print("=" * 60)
    print("XLSX to CSV Merger - Starting Application")
    print("=" * 60)
    
    # Check if we're in a virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("Setting up virtual environment...")
        
        # Create virtual environment if it doesn't exist
        if not os.path.exists('venv'):
            print("Creating virtual environment...")
            subprocess.run([sys.executable, '-m', 'venv', 'venv'], check=True)
        
        # Determine the correct activation command based on OS
        if platform.system() == "Windows":
            activate_script = os.path.join('venv', 'Scripts', 'activate.bat')
            python_exe = os.path.join('venv', 'Scripts', 'python.exe')
        else:
            activate_script = os.path.join('venv', 'bin', 'activate')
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
        
        # Launch the application
        print("\nLaunching application...")
        try:
            subprocess.run([python_exe, 'xlsx_merger.py'], check=True)
        except subprocess.CalledProcessError as e:
            print(f"✗ Error launching application: {e}")
            input("Press Enter to exit...")
            return
    else:
        # Already in virtual environment, just launch
        print("Virtual environment detected. Launching application...")
        try:
            import xlsx_merger
            xlsx_merger.main()
        except Exception as e:
            print(f"✗ Error: {e}")
            input("Press Enter to exit...")

if __name__ == "__main__":
    main()
