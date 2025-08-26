# 🍎 Mac Installation Guide - Generic Excel File Merger

## 🚀 Quick Start (Recommended)

### **Option 1: One-Click Launch (Easiest)**
1. **Download** all files to a folder on your Mac
2. **Double-click** `run_mac.sh` ⭐ **Easiest way!**
3. **Wait** for setup to complete (5-10 minutes first time)
4. **Use** the web interface in your browser

### **Option 2: Terminal Launch**
1. **Open Terminal** (Applications → Utilities → Terminal)
2. **Navigate** to the project folder: `cd /path/to/Excel_Merger`
3. **Run**: `./run_mac.sh`
4. **Wait** for setup to complete
5. **Use** the web interface in your browser

---

## 📋 Prerequisites

### **Python Installation**
- **Download** Python 3.8+ from [python.org](https://python.org)
- **Alternative**: Use Homebrew: `brew install python`
- **Verify**: Open Terminal and type `python3 --version`

### **System Requirements**
- **macOS 10.14+** (Mojave or later)
- **4GB RAM** minimum (8GB+ recommended for large files)
- **500MB** free disk space
- **Internet connection** for first-time package installation

---

## 🔧 Installation Steps

### **Step 1: Download Files**
1. Download all project files to a folder (e.g., `~/Desktop/Excel_Merger/`)
2. Ensure these files are present:
   - `run_mac.sh` ⭐ **Main launcher**
   - `web_merger.py` ⭐ **Core application**
   - `requirements.txt` ⭐ **Required packages**
   - `templates/` folder ⭐ **Web interface**

### **Step 2: Make Script Executable**
1. **Open Terminal**
2. **Navigate** to the project folder:
   ```bash
   cd ~/Desktop/Excel_Merger
   ```
3. **Make script executable**:
   ```bash
   chmod +x run_mac.sh
   ```

### **Step 3: First Run Setup**
1. **Double-click** `run_mac.sh` or run `./run_mac.sh` in Terminal
2. **Wait** for automatic setup (5-10 minutes first time):
   - Python environment creation
   - Package installation
   - Application startup
3. **Browser** will open automatically to `http://localhost:5000`

### **Step 4: Use the Application**
1. **Upload** your Excel files (.xlsx or .xls)
2. **Analyze** column compatibility automatically
3. **Select** a primary key for merging
4. **Choose** data transformation options
5. **Click** "Merge Files"
6. **Download** the merged CSV
7. **Close** the application when done

---

## 🎯 Features

### **What It Does**
- ✅ **Merge any Excel files** into one CSV (no fixed column requirements)
- ✅ **Smart column detection** with visual compatibility analysis
- ✅ **Primary key selection** with intelligent recommendations
- ✅ **Data transformations**: String capitalization and decimal-to-integer conversion
- ✅ **Read all sheets** automatically from each Excel file
- ✅ **Remove duplicates** based on your chosen primary key
- ✅ **Handle large files** (up to 500MB each)

### **Smart Column Analysis**
- 🔍 **Automatic compatibility scoring** between your files
- 🎨 **Color-coded column status** (Common, Unique, Missing)
- 📝 **Sample data preview** from each column
- 🔑 **Primary key recommendations** based on data analysis

### **Data Transformation Options**
- 🔤 **String Capitalization**: Convert all text to UPPERCASE
- 🔢 **Decimal to Integer**: Round decimal numbers to whole numbers
- 📋 **Live Preview**: See transformations before processing

---

## 🚨 Troubleshooting

### **Common Issues**

#### **"Permission denied" when running script**
- **Solution**: Make script executable: `chmod +x run_mac.sh`
- **Alternative**: Run in Terminal: `./run_mac.sh`

#### **"Python3: command not found"**
- **Solution**: Install Python from [python.org](https://python.org)
- **Alternative**: Use Homebrew: `brew install python`

#### **"Port 5000 is in use"**
- **Solution**: Close other applications using port 5000
- **Alternative**: Wait a few minutes and try again

#### **"Failed to install packages"**
- **Solution**: Check internet connection
- **Alternative**: Try running in Terminal with verbose output

#### **"Application won't start"**
- **Solution**: Ensure all files are in the same folder
- **Check**: Python 3.8+ is installed
- **Verify**: Script has execute permissions

### **Getting Help**
1. **Check** the error message in Terminal
2. **Ensure** all files are in the same folder
3. **Verify** Python 3.8+ is installed
4. **Try** running in Terminal for detailed error messages

---

## 📁 File Structure

```
Excel_Merger/
├── run_mac.sh                 ⭐ Double-click to run
├── web_merger.py              ⭐ Core application
├── start_web_app.py           ⭐ Alternative launcher
├── cli_merger.py              ⭐ Command-line version
├── requirements.txt            ⭐ Required packages
├── templates/                  ⭐ Web interface
│   └── index.html
├── README.md                   ⭐ Main documentation
├── MAC_INSTALLATION.md         ⭐ This guide
├── WINDOWS_INSTALLATION.md     ⭐ Windows guide
└── WINDOWS_README.md           ⭐ Windows quick start
```

---

## 🎉 Success!

Once running, you'll see:
- **Web interface** in your browser
- **Upload area** for Excel files
- **Column analysis** with compatibility score
- **Primary key selection** with smart recommendations
- **Data transformation options** for customization
- **Merge button** to process files
- **Download link** for the result

### **Usage Tips**
- **Close** the application when not in use
- **Keep** all files in the same folder
- **Don't move** files while the app is running
- **Large files** may take several minutes to process
- **Use transformations** to clean and standardize your data

---

## 🔄 Updates

To update the application:
1. **Download** new files
2. **Replace** old files
3. **Restart** the application

---

## 🍎 Mac-Specific Features

### **Terminal Integration**
- **Native Terminal support** for power users
- **Colored output** for better readability
- **Automatic browser opening** using `open` command
- **Homebrew compatibility** for package management

### **macOS Integration**
- **Native file permissions** handling
- **System Python** detection and management
- **Automatic browser** launching
- **Terminal-friendly** script execution

---

**Need help?** Check the error messages in Terminal for specific issues, or refer to the main README.md for general troubleshooting.
