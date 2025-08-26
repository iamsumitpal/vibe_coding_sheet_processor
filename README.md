# 🔗 Generic Excel File Merger

A powerful, user-friendly application to merge any Excel files into a single CSV with intelligent column detection, primary key selection, and automatic duplicate removal.

## ✨ Features

### **Smart Column Detection**
- 🔍 **Automatic Analysis**: Analyzes column compatibility between files
- 🎨 **Visual Feedback**: Color-coded column status (Common, Unique, Missing)
- 📊 **Compatibility Score**: Shows how well your files match
- 📝 **Sample Data**: Preview actual data from each column

### **Flexible Primary Key Selection**
- 🔑 **Smart Suggestions**: Recommends best primary key candidates
- 📈 **Uniqueness Analysis**: Shows uniqueness ratios for each column
- 🎯 **User Choice**: Select any column as your primary key
- ✅ **Validation**: Ensures selected key exists in both files

### **Advanced Processing**
- 📚 **Multi-Sheet Support**: Automatically reads all sheets from Excel files
- 🗑️ **Duplicate Removal**: Removes duplicates based on your chosen primary key
- 💾 **Large File Handling**: Optimized for files up to 500MB each
- 🚀 **Memory Efficient**: Processes files in chunks to handle millions of rows

### **User Experience**
- 🌐 **Web Interface**: Clean, modern web-based application
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile
- 🎨 **Visual Feedback**: Progress indicators and status messages
- 📥 **Easy Download**: One-click CSV download after processing

## 🚀 Quick Start

### **🌍 Cross-Platform (Recommended)**
1. **Download** all files to a folder on your computer
2. **Run** `python launch.py` ⭐ **Works on any platform!**
3. **Wait** for setup to complete (5-10 minutes first time)
4. **Use** the web interface in your browser

📖 **Universal Guide**: See `UNIVERSAL_README.md` for all platforms

### **Windows Users** 🪟
1. **Download** all files to a folder on your computer
2. **Double-click** `START_APPLICATION.bat` ⭐ **Easiest way!**
3. **Wait** for setup to complete (5-10 minutes first time)
4. **Use** the web interface in your browser

**Windows Installation Options:**
- **🚀 One-Click**: `START_APPLICATION.bat` (simplest)
- **🔧 Auto-Installer**: `INSTALL_WINDOWS.bat` (creates desktop shortcut)
- **🐍 Python Launcher**: `launch_windows.py` (smart setup)
- **📋 Traditional**: `run_windows.bat` (step-by-step)

📖 **Windows Quick Start**: See `WINDOWS_README.md`  
📚 **Detailed Windows Guide**: See `WINDOWS_INSTALLATION.md`

### **Mac Users** 🍎
1. **Double-click** `run_mac.sh` ⭐ **Easiest way!**
2. **Wait** for setup to complete
3. **Use** the web interface in your browser

**Mac Installation Options:**
- **🍎 One-Click**: `run_mac.sh` (double-click to run)
- **💻 Terminal**: `./run_mac.sh` (command line)

📖 **Mac Guide**: See `MAC_INSTALLATION.md`

### **Advanced Users**
1. **Install Python 3.8+** and required packages
2. **Run** `python web_merger.py` or `python launch.py`
3. **Open** browser to `http://localhost:5000`

## 🔄 How It Works

### **Step 1: Upload Files**
- Upload any two Excel files (.xlsx or .xls)
- Files are automatically analyzed for column compatibility

### **Step 2: Column Analysis**
- **Compatibility Score**: Shows how well your files match
- **Column Status**: Visual representation of common, unique, and missing columns
- **Sample Data**: Preview actual values from each column
- **Data Types**: See the data type of each column

### **Step 3: Primary Key Selection**
- **Smart Recommendations**: Best primary key candidates are highlighted
- **Uniqueness Analysis**: Shows how unique each column is in both files
- **User Choice**: Select any column as your primary key for merging

### **Step 4: Merge & Download**
- **Automatic Processing**: Files are merged using your selected primary key
- **Duplicate Removal**: Removes duplicates based on the primary key
- **CSV Output**: Download the merged result as a CSV file

## 📊 Column Analysis Features

### **Visual Column Status**
- 🟢 **Common Columns**: Present in both files (green)
- 🟡 **Unique Columns**: Present in only one file (yellow)
- 🔴 **Missing Columns**: Not present in the other file (red)

### **Compatibility Scoring**
- **80%+**: Excellent compatibility - many matching columns
- **50-79%**: Good compatibility - some matching columns
- **<50%**: Low compatibility - few matching columns

### **Primary Key Analysis**
- **Perfect Primary Key**: 100% unique values in both files
- **Good Candidate**: 90%+ unique values in both files
- **Common Column**: Standard column present in both files

## 🎯 Use Cases

### **Data Consolidation**
- Merge customer databases from different sources
- Combine product catalogs from multiple vendors
- Consolidate sales data from different regions

### **Data Cleaning**
- Remove duplicate records across multiple files
- Standardize data formats and structures
- Identify data inconsistencies between sources

### **Business Intelligence**
- Combine data from different departments
- Merge historical data with current records
- Create unified datasets for analysis

## 📁 File Requirements

### **Supported Formats**
- **Input**: Excel files (.xlsx, .xls)
- **Output**: CSV files
- **Size Limit**: Up to 500MB per file

### **Column Requirements**
- **No Fixed Schema**: Works with any column structure
- **Primary Key**: Must exist in both files
- **Data Types**: Automatically detected and handled

### **Multi-Sheet Support**
- **Automatic Detection**: Reads all sheets from each Excel file
- **Consistent Structure**: All sheets should have similar column layouts
- **Efficient Processing**: Handles complex multi-sheet structures

## 🚨 Troubleshooting

### **Common Issues**

#### **"Python is not recognized"**
- **Solution**: Install Python from [python.org](https://python.org)
- **Important**: Check "Add Python to PATH" during installation

#### **"Port 5000 is in use"**
- **Solution**: Close other applications using port 5000
- **Alternative**: Wait a few minutes and try again

#### **"Failed to install packages"**
- **Solution**: Check internet connection
- **Alternative**: Run as Administrator

#### **"No compatible columns found"**
- **Solution**: Check if your files have any columns with similar names
- **Alternative**: Rename columns to match between files

### **Getting Help**
1. **Check** the error message in the command window
2. **Ensure** all files are in the same folder
3. **Verify** Python 3.8+ is installed
4. **Try** running as Administrator

## 📁 File Structure

```
Excel_Merger/
├── START_APPLICATION.bat      ⭐ Double-click to run (Windows)
├── launch_windows.py          ⭐ Python launcher (Windows)
├── run_windows.bat            ⭐ Traditional launcher (Windows)
├── run_mac.sh                 ⭐ Mac launcher
├── web_merger.py              ⭐ Core application
├── start_web_app.py           ⭐ Web app launcher
├── cli_merger.py              ⭐ Command-line version
├── requirements.txt            ⭐ Required packages
├── templates/                  ⭐ Web interface
│   └── index.html
├── README.md                   ⭐ This documentation
├── WINDOWS_INSTALLATION.md    ⭐ Windows-specific guide
├── QUICK_START.md             ⭐ Quick start guide
└── LARGE_FILE_SOLUTION.md     ⭐ Large file handling guide
```

## 🔄 Updates

To update the application:
1. **Download** new files
2. **Replace** old files
3. **Restart** the application

---

**Need help?** Check the error messages in the command window for specific issues, or refer to the platform-specific installation guides.
