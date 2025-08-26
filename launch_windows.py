#!/usr/bin/env python3
"""
Windows Launcher for XLSX to CSV Merger
This script provides a user-friendly way to launch the application on Windows.
"""

import os
import sys
import subprocess
import webbrowser
import time
import platform

def print_banner():
    """Print the application banner."""
    print("=" * 60)
    print("    Generic Excel File Merger - Windows Launcher")
    print("=" * 60)
    print()
    print("Features:")
    print("  ✓ Merge any Excel files into one CSV")
    print("  ✓ Smart column detection and compatibility analysis")
    print("  ✓ Primary key selection with intelligent recommendations")
    print("  ✓ Automatic multi-sheet support")
    print("  ✓ Handle large files (up to 500MB each)")
    print("  ✓ Simple web interface")
    print()
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ ERROR: Python 3.8 or higher is required!")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        print()
        print("Please install Python 3.8+ from: https://python.org")
        print("Make sure to check 'Add Python to PATH' during installation")
        input("Press Enter to exit...")
        return False
    return True

def setup_virtual_environment():
    """Set up virtual environment if it doesn't exist."""
    if not os.path.exists("venv"):
        print("📦 Creating virtual environment...")
        try:
            subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
            print("✅ Virtual environment created successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to create virtual environment")
            return False
    else:
        print("✅ Virtual environment found")
    return True

def install_requirements():
    """Install required packages."""
    print("📥 Installing required packages...")
    
    # Activate virtual environment and install packages
    if platform.system() == "Windows":
        activate_script = os.path.join("venv", "Scripts", "activate.bat")
        pip_path = os.path.join("venv", "Scripts", "pip.exe")
    else:
        activate_script = os.path.join("venv", "bin", "activate")
        pip_path = os.path.join("venv", "bin", "pip")
    
    try:
        # Upgrade pip first
        subprocess.run([pip_path, "install", "--upgrade", "pip"], check=True)
        
        # Install requirements
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
        print("✅ Packages installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install packages")
        return False

def launch_application():
    """Launch the web application."""
    print("🚀 Starting XLSX Merger Application...")
    print()
    print("The application will open in your default web browser.")
    print("If it doesn't open automatically, go to: http://localhost:5000")
    print()
    print("Press Ctrl+C in this window to stop the server")
    print()
    print("=" * 60)
    print()
    
    # Wait a moment for user to read
    time.sleep(2)
    
    # Launch the web application
    try:
        # Start the server
        if platform.system() == "Windows":
            python_path = os.path.join("venv", "Scripts", "python.exe")
        else:
            python_path = os.path.join("venv", "bin", "python")
        
        # Open browser after a short delay
        def open_browser():
            time.sleep(3)
            try:
                webbrowser.open("http://localhost:5000")
            except:
                pass
        
        import threading
        browser_thread = threading.Thread(target=open_browser)
        browser_thread.daemon = True
        browser_thread.start()
        
        # Launch the application
        subprocess.run([python_path, "web_merger.py"])
        
    except KeyboardInterrupt:
        print("\n\n🛑 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error launching application: {e}")
    
    print("\nPress Enter to exit...")
    input()

def main():
    """Main function."""
    try:
        print_banner()
        
        # Check Python version
        if not check_python_version():
            return
        
        print(f"✅ Python {sys.version.split()[0]} found")
        print()
        
        # Set up virtual environment
        if not setup_virtual_environment():
            input("Press Enter to exit...")
            return
        
        print()
        
        # Install requirements
        if not install_requirements():
            input("Press Enter to exit...")
            return
        
        print()
        
        # Launch application
        launch_application()
        
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
