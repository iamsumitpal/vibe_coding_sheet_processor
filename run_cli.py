#!/usr/bin/env python3
"""
Simple launcher for the command-line XLSX Merger.
This is useful for very large files that might cause issues with the web interface.
"""

import os
import sys
import subprocess
import platform

def main():
    """Main launcher function."""
    print("=" * 80)
    print("XLSX to CSV Merger - Command Line Launcher")
    print("=" * 80)
    print("This version is optimized for very large files (millions of rows)")
    print("and provides detailed progress information.")
    print("=" * 80)
    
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
        
        # Show usage instructions
        print("\n" + "=" * 80)
        print("USAGE INSTRUCTIONS:")
        print("=" * 80)
        print("To merge your XLSX files, use this command:")
        print(f"\n{python_exe} cli_merger.py file1.xlsx file2.xlsx output.csv")
        print("\nExample:")
        print(f"{python_exe} cli_merger.py data1.xlsx data2.xlsx merged_output.csv")
        print("\nFor more options:")
        print(f"{python_exe} cli_merger.py --help")
        print("\n" + "=" * 80)
        
        # Ask if user wants to run now
        response = input("Do you want to run the merger now? (y/n): ").lower().strip()
        
        if response in ['y', 'yes']:
            print("\nPlease provide the file paths:")
            file1 = input("First XLSX file path: ").strip()
            file2 = input("Second XLSX file path: ").strip()
            output = input("Output CSV file path: ").strip()
            
            if file1 and file2 and output:
                print(f"\nRunning: {python_exe} cli_merger.py {file1} {file2} {output}")
                try:
                    subprocess.run([python_exe, 'cli_merger.py', file1, file2, output], check=True)
                except subprocess.CalledProcessError as e:
                    print(f"Error running merger: {e}")
            else:
                print("Invalid file paths provided.")
        else:
            print("\nYou can run the merger later using the command shown above.")
            
    else:
        # Already in virtual environment, show usage
        print("Virtual environment detected.")
        print("\nTo merge your XLSX files, use:")
        print("python cli_merger.py file1.xlsx file2.xlsx output.csv")
        print("\nFor more options:")
        print("python cli_merger.py --help")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
