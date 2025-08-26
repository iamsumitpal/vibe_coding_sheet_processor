# 🪟 Generic Excel File Merger - Windows Quick Start

## 🚀 **One-Click Launch (Easiest)**

**Just double-click `START_APPLICATION.bat` and wait for the browser to open!**

---

## 📋 **What You Need**

- **Windows 10/11** (Windows 7+ may work)
- **Python 3.8+** installed from [python.org](https://python.org)
- **Internet connection** (first time only, for package installation)

---

## 🔧 **Installation Options**

### **Option 1: Automatic Installer (Recommended)**
1. **Double-click** `INSTALL_WINDOWS.bat`
2. **Wait** for automatic setup (5-10 minutes)
3. **Use** the desktop shortcut created

### **Option 2: Simple Launcher**
1. **Double-click** `START_APPLICATION.bat`
2. **Wait** for setup to complete
3. **Browser opens** automatically

### **Option 3: Python Launcher**
1. **Double-click** `launch_windows.py`
2. **Follow** on-screen instructions
3. **Wait** for setup to complete

---

## 🎯 **How to Use**

### **Step 1: Launch**
- Double-click any of the launcher files above
- Wait for the web browser to open automatically
- You'll see the application at `http://localhost:5000`

### **Step 2: Upload Files**
- **Click** "Choose File" for your first Excel file
- **Click** "Choose File" for your second Excel file
- **Click** "Analyze Column Compatibility"

### **Step 3: Review Analysis**
- **See compatibility score** between your files
- **Review column status** (Common, Unique, Missing)
- **Check sample data** from each column

### **Step 4: Select Primary Key**
- **Choose** which column to use for identifying unique records
- **Smart recommendations** are highlighted
- **Click** on your preferred column

### **Step 5: Merge & Download**
- **Click** "Merge Files"
- **Wait** for processing to complete
- **Click** "Download Merged CSV"

---

## 🎨 **What You'll See**

### **Column Analysis**
- 🟢 **Green**: Columns present in both files
- 🟡 **Yellow**: Columns unique to one file
- 🔴 **Red**: Missing columns

### **Compatibility Score**
- **80%+**: Excellent - many matching columns
- **50-79%**: Good - some matching columns
- **<50%**: Low - few matching columns

### **Primary Key Options**
- **Perfect Primary Key**: 100% unique values
- **Good Candidate**: 90%+ unique values
- **Common Column**: Standard column in both files

---

## 🚨 **Troubleshooting**

### **"Python is not recognized"**
- Install Python from [python.org](https://python.org)
- **Important**: Check "Add Python to PATH" during installation

### **"Port 5000 is in use"**
- Close other applications using port 5000
- Wait a few minutes and try again

### **"Failed to install packages"**
- Check your internet connection
- Try running as Administrator

### **"Application won't start"**
- Ensure all files are in the same folder
- Verify Python 3.8+ is installed

---

## 📁 **File Structure**

```
Excel_Merger/
├── START_APPLICATION.bat      ⭐ Double-click to run
├── INSTALL_WINDOWS.bat        ⭐ Automatic installer
├── launch_windows.py          ⭐ Python launcher
├── run_windows.bat            ⭐ Traditional launcher
├── Create_Desktop_Shortcut.bat ⭐ Creates desktop shortcut
├── web_merger.py              ⭐ Core application
├── requirements.txt            ⭐ Required packages
├── templates/                  ⭐ Web interface
├── README.md                   ⭐ Full documentation
├── WINDOWS_INSTALLATION.md    ⭐ Detailed Windows guide
└── WINDOWS_README.md          ⭐ This quick start guide
```

---

## 🎉 **Success!**

Once running, you can:
- **Merge any Excel files** (no column restrictions)
- **See column compatibility** with visual feedback
- **Choose any column** as your primary key
- **Handle large files** up to 500MB each
- **Process multiple sheets** automatically

---

## 🔄 **Updates**

To update:
1. **Download** new files
2. **Replace** old files
3. **Restart** the application

---

**Need help?** Check the error messages in the command window, or see `WINDOWS_INSTALLATION.md` for detailed troubleshooting.
