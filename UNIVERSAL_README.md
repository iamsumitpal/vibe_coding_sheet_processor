# 🌍 Universal Installation Guide - Generic Excel File Merger

## 🚀 **Cross-Platform Quick Start**

### **Windows Users** 🪟
1. **Double-click** `START_APPLICATION.bat` ⭐ **Easiest!**
2. **Alternative**: `INSTALL_WINDOWS.bat` (creates desktop shortcut)

### **Mac Users** 🍎
1. **Double-click** `run_mac.sh` ⭐ **Easiest!**
2. **Alternative**: Run `./run_mac.sh` in Terminal

### **Any Platform** 🌍
1. **Run** `python launch.py` ⭐ **Universal launcher**
2. **Alternative**: `python web_merger.py` directly

---

## 📋 **What You Need**

### **Prerequisites**
- **Python 3.8+** installed from [python.org](https://python.org)
- **4GB RAM** minimum (8GB+ recommended for large files)
- **500MB** free disk space
- **Internet connection** for first-time package installation

### **System Support**
- ✅ **Windows 10/11** (Windows 7+ may work)
- ✅ **macOS 10.14+** (Mojave or later)
- ✅ **Linux** (Ubuntu 18.04+, CentOS 7+, etc.)

---

## 🔧 **Installation by Platform**

### **🪟 Windows Installation**

#### **Option 1: One-Click Launch**
1. **Download** all files to a folder
2. **Double-click** `START_APPLICATION.bat`
3. **Wait** for setup (5-10 minutes first time)
4. **Use** the web interface

#### **Option 2: Automatic Installer**
1. **Double-click** `INSTALL_WINDOWS.bat`
2. **Wait** for complete setup
3. **Use** the desktop shortcut created

#### **Option 3: Python Launcher**
1. **Double-click** `launch_windows.py`
2. **Follow** on-screen instructions
3. **Wait** for setup to complete

📖 **Detailed Guide**: See `WINDOWS_INSTALLATION.md`

### **🍎 Mac Installation**

#### **Option 1: One-Click Launch**
1. **Download** all files to a folder
2. **Double-click** `run_mac.sh`
3. **Wait** for setup (5-10 minutes first time)
4. **Use** the web interface

#### **Option 2: Terminal Launch**
1. **Open Terminal** (Applications → Utilities → Terminal)
2. **Navigate** to project folder: `cd /path/to/Excel_Merger`
3. **Make executable**: `chmod +x run_mac.sh`
4. **Run**: `./run_mac.sh`

📖 **Detailed Guide**: See `MAC_INSTALLATION.md`

### **🌍 Universal Installation**

#### **Python Launcher (Any Platform)**
1. **Open terminal/command prompt**
2. **Navigate** to project folder
3. **Run**: `python launch.py`
4. **Follow** on-screen instructions

#### **Direct Launch (Advanced Users)**
1. **Open terminal/command prompt**
2. **Navigate** to project folder
3. **Run**: `python web_merger.py`
4. **Open browser** to `http://localhost:5000`

---

## 🎯 **Features**

### **Smart Excel Processing**
- ✅ **Merge any Excel files** into one CSV (no fixed schema)
- ✅ **Smart column detection** with compatibility analysis
- ✅ **Primary key selection** with intelligent recommendations
- ✅ **Data transformations**: String capitalization & decimal-to-integer
- ✅ **Multi-sheet support** (reads all sheets automatically)
- ✅ **Duplicate removal** based on your chosen primary key
- ✅ **Large file handling** (up to 500MB each)

### **User Experience**
- 🌐 **Web interface** works on any device
- 📱 **Responsive design** for desktop, tablet, mobile
- 🎨 **Visual feedback** with color-coded columns
- 📊 **Live preview** of data transformations
- 🚀 **One-click processing** with progress tracking

---

## 🔄 **How It Works**

### **Step 1: Upload & Analyze**
1. **Upload** any two Excel files (.xlsx or .xls)
2. **Click** "Analyze Column Compatibility"
3. **See** compatibility score and column analysis

### **Step 2: Review & Configure**
1. **Review** column status (Common, Unique, Missing)
2. **Select** primary key for merging
3. **Choose** data transformation options
4. **Preview** transformations before processing

### **Step 3: Process & Download**
1. **Click** "Merge Files"
2. **Wait** for processing to complete
3. **Download** the merged, transformed CSV

---

## 🎨 **Column Analysis Features**

### **Visual Column Status**
- 🟢 **Common Columns**: Present in both files
- 🟡 **Unique Columns**: Present in only one file
- 🔴 **Missing Columns**: Not present in the other file

### **Compatibility Scoring**
- **80%+**: Excellent compatibility
- **50-79%**: Good compatibility
- **<50%**: Low compatibility

### **Primary Key Analysis**
- **Perfect Primary Key**: 100% unique values
- **Good Candidate**: 90%+ unique values
- **Common Column**: Standard column in both files

---

## 🔄 **Data Transformation Options**

### **String Capitalization**
- **What**: Convert all text to UPPERCASE
- **Headers**: Remain unchanged
- **Example**: "hello world" → "HELLO WORLD"

### **Decimal to Integer**
- **What**: Round decimal numbers to whole numbers
- **Smart**: Only converts whole decimals (1.0 → 1)
- **Example**: 1.0 → 1, 2.5 → 2.5 (unchanged)

---

## 🚨 **Troubleshooting**

### **Common Issues**

#### **"Python is not recognized"**
- **Solution**: Install Python from [python.org](https://python.org)
- **Windows**: Check "Add Python to PATH" during installation
- **Mac**: Use Homebrew: `brew install python`

#### **"Permission denied" (Mac/Linux)**
- **Solution**: Make script executable: `chmod +x run_mac.sh`
- **Alternative**: Run in Terminal: `./run_mac.sh`

#### **"Port 5000 is in use"**
- **Solution**: Close other applications using port 5000
- **Alternative**: Wait a few minutes and try again

#### **"Failed to install packages"**
- **Solution**: Check internet connection
- **Alternative**: Run as Administrator (Windows) or with sudo (Mac/Linux)

### **Getting Help**
1. **Check** error messages in terminal/command prompt
2. **Ensure** all files are in the same folder
3. **Verify** Python 3.8+ is installed
4. **Try** platform-specific launchers first

---

## 📁 **File Structure**

```
Excel_Merger/
├── 🪟 Windows Launchers
│   ├── START_APPLICATION.bat      ⭐ One-click launch
│   ├── INSTALL_WINDOWS.bat        ⭐ Auto-installer
│   ├── launch_windows.py          ⭐ Python launcher
│   └── run_windows.bat            ⭐ Traditional launcher
├── 🍎 Mac Launchers
│   └── run_mac.sh                 ⭐ One-click launch
├── 🌍 Universal Launchers
│   ├── launch.py                  ⭐ Cross-platform launcher
│   └── web_merger.py              ⭐ Core application
├── 📦 Dependencies
│   ├── requirements.txt            ⭐ Required packages
│   └── templates/                  ⭐ Web interface
├── 📚 Documentation
│   ├── README.md                   ⭐ Main guide
│   ├── UNIVERSAL_README.md         ⭐ This guide
│   ├── WINDOWS_INSTALLATION.md     ⭐ Windows guide
│   ├── WINDOWS_README.md           ⭐ Windows quick start
│   └── MAC_INSTALLATION.md         ⭐ Mac guide
└── 🛠️ Utilities
    ├── cli_merger.py              ⭐ Command-line version
    └── Create_Desktop_Shortcut.bat ⭐ Desktop shortcut creator
```

---

## 🎉 **Success!**

Once running, you can:
- **Merge any Excel files** with any column structure
- **See column compatibility** with visual feedback
- **Choose any column** as your primary key
- **Transform data** with capitalization and integer conversion
- **Handle large files** up to 500MB each
- **Process multiple sheets** automatically

---

## 🔄 **Updates**

To update:
1. **Download** new files
2. **Replace** old files
3. **Restart** the application

---

## 🌍 **Cross-Platform Benefits**

### **Consistent Experience**
- **Same features** on all platforms
- **Unified interface** regardless of OS
- **Consistent workflow** for all users

### **Easy Deployment**
- **Single codebase** for all platforms
- **Automatic platform detection**
- **Platform-specific optimizations**

### **Universal Accessibility**
- **Works anywhere** Python runs
- **No OS-specific dependencies**
- **Easy sharing** between platforms

---

**Need help?** Check platform-specific guides or refer to the main README.md for detailed troubleshooting.
