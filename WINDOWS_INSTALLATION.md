# 🪟 Windows Installation Guide - Generic Excel File Merger

## 🚀 Quick Start (Recommended)

### **Option 1: Double-Click to Run (Easiest)**
1. **Download** all files to a folder on your computer
2. **Double-click** `START_APPLICATION.bat`
3. **Wait** for the application to start
4. **Use** the web interface in your browser

### **Option 2: Python Launcher**
1. **Double-click** `launch_windows.py`
2. **Follow** the on-screen instructions
3. **Wait** for setup to complete
4. **Use** the web interface

### **Option 3: Traditional Batch File**
1. **Double-click** `run_windows.bat`
2. **Wait** for setup to complete
3. **Use** the web interface

---

## 📋 Prerequisites

### **Python Installation**
- **Download** Python 3.8+ from [python.org](https://python.org)
- **Important**: Check "Add Python to PATH" during installation
- **Verify**: Open Command Prompt and type `python --version`

### **System Requirements**
- **Windows 10/11** (Windows 7+ may work)
- **4GB RAM** minimum (8GB+ recommended for large files)
- **500MB** free disk space
- **Internet connection** for first-time package installation

---

## 🔧 Installation Steps

### **Step 1: Download Files**
1. Download all project files to a folder (e.g., `C:\Excel_Merger\`)
2. Ensure these files are present:
   - `launch_windows.py` ⭐ **Main launcher**
   - `web_merger.py` ⭐ **Core application**
   - `requirements.txt` ⭐ **Required packages**
   - `templates/` folder ⭐ **Web interface**
   - `START_APPLICATION.bat` ⭐ **Easy launcher**

### **Step 2: First Run Setup**
1. **Double-click** `START_APPLICATION.bat`
2. **Wait** for automatic setup (5-10 minutes first time):
   - Python environment creation
   - Package installation
   - Application startup
3. **Browser** will open automatically to `http://localhost:5000`

### **Step 3: Use the Application**
1. **Upload** your Excel files (.xlsx or .xls)
2. **Analyze** column compatibility automatically
3. **Select** a primary key for merging
4. **Click** "Merge Files"
5. **Download** the merged CSV
6. **Close** the application when done

---

## 🎯 Features

### **What It Does**
- ✅ **Merge any Excel files** into one CSV (no fixed column requirements)
- ✅ **Smart column detection** with visual compatibility analysis
- ✅ **Primary key selection** with intelligent recommendations
- ✅ **Read all sheets** automatically from each Excel file
- ✅ **Remove duplicates** based on your chosen primary key
- ✅ **Handle large files** (up to 500MB each)

### **Smart Column Analysis**
- 🔍 **Automatic compatibility scoring** between your files
- 🎨 **Color-coded column status** (Common, Unique, Missing)
- 📝 **Sample data preview** from each column
- 🔑 **Primary key recommendations** based on data analysis

---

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

#### **"Application won't start"**
- **Solution**: Ensure all files are in the same folder
- **Check**: Python 3.8+ is installed

### **Getting Help**
1. **Check** the error message in the command window
2. **Ensure** all files are in the same folder
3. **Verify** Python 3.8+ is installed
4. **Try** running as Administrator

---

## 📁 File Structure

```
Excel_Merger/
├── START_APPLICATION.bat      ⭐ Double-click to run
├── launch_windows.py          ⭐ Python launcher
├── run_windows.bat            ⭐ Traditional launcher
├── web_merger.py              ⭐ Core application
├── requirements.txt            ⭐ Required packages
├── templates/                  ⭐ Web interface
│   └── index.html
├── README.md                   ⭐ Documentation
└── WINDOWS_INSTALLATION.md    ⭐ This guide
```

---

## 🎉 Success!

Once running, you'll see:
- **Web interface** in your browser
- **Upload area** for Excel files
- **Column analysis** with compatibility score
- **Primary key selection** with smart recommendations
- **Merge button** to process files
- **Download link** for the result

### **Usage Tips**
- **Close** the application when not in use
- **Keep** all files in the same folder
- **Don't move** files while the app is running
- **Large files** may take several minutes to process

---

## 🔄 Updates

To update the application:
1. **Download** new files
2. **Replace** old files
3. **Restart** the application

---

**Need help?** Check the error messages in the command window for specific issues.
