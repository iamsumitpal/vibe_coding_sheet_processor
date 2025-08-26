# 🆕 Multi-Sheet Support - Now Available!

## ✨ **New Feature: Automatic Multi-Sheet Processing**

Your XLSX Merger now automatically handles Excel files with **multiple sheets/tabs**! No more manual sheet selection or data loss.

## 🎯 **What This Means for You**

### **Before (Single Sheet Only)**
- ❌ Only processed the first sheet
- ❌ Lost data in other sheets
- ❌ Had to manually combine sheets first

### **Now (Multi-Sheet Support)**
- ✅ **Automatically reads ALL sheets** from each Excel file
- ✅ **Combines all sheet data** within each file
- ✅ **Merges all data** from both files
- ✅ **Removes duplicates** across all sheets
- ✅ **Single CSV output** with complete data

## 🔄 **How Multi-Sheet Processing Works**

### **Step 1: Read All Sheets**
```
File 1: data.xlsx
├── Sheet1: 500,000 rows
├── Sheet2: 300,000 rows
└── Sheet3: 200,000 rows

File 2: more_data.xlsx
├── Sheet1: 400,000 rows
└── Sheet2: 100,000 rows
```

### **Step 2: Combine Sheets Within Each File**
```
File 1 Combined: 1,000,000 rows (500K + 300K + 200K)
File 2 Combined: 500,000 rows (400K + 100K)
```

### **Step 3: Merge Files and Remove Duplicates**
```
Total Combined: 1,500,000 rows
After Duplicate Removal: 1,450,000 rows
Final Output: Single CSV with all data
```

## 📋 **Requirements for Multi-Sheet Files**

### **Column Structure Must Match**
- **All sheets** must have the same column names
- **Column order** can be different
- **Data types** should be consistent

### **Required Columns (All Sheets)**
- `product_id`
- `media_reward_type`
- `media_component_type`
- `media_reward_amount`
- `media_review_cap`
- `text_review_incentivised`
- `text_review_reward_type`
- `text_review_reward_amount`
- `text_review_cap`

## 🚀 **How to Use Multi-Sheet Support**

### **Web Application (Recommended)**
1. **Double-click** `start_web_app.py`
2. **Upload your multi-sheet Excel files**
3. **Click "Merge Files"**
4. **All sheets are automatically processed!**

### **Command-Line Version**
```bash
# Process ALL sheets (default)
python cli_merger.py file1.xlsx file2.xlsx output.csv

# Process specific sheet only
python cli_merger.py -s "Sheet1" file1.xlsx file2.xlsx output.csv
```

## 📊 **Real-World Example**

### **Your Current Files**
```
Incentivised Product List.xlsx
├── Sheet1: 904,848 rows
├── Sheet2: 150,000 rows (if exists)
└── Sheet3: 75,000 rows (if exists)

Incentivised Products - central sheet.xlsx
├── Sheet1: 111,477 rows
└── Sheet2: 50,000 rows (if exists)
```

### **Before Multi-Sheet Support**
- **Total processed**: 904,848 + 111,477 = 1,016,325 rows
- **Missing data**: Any data in additional sheets

### **With Multi-Sheet Support**
- **Total processed**: ALL rows from ALL sheets
- **Complete data**: Nothing is lost or missed

## 🔍 **What You'll See in the Logs**

### **Web Application**
```
Reading first file: data.xlsx
Reading all sheets...
  - Sheet 'Sheet1': 500,000 rows
  - Sheet 'Sheet2': 300,000 rows
  - Sheet 'Sheet3': 200,000 rows
Successfully read 1,000,000 total rows from 3 sheets in data.xlsx
```

### **Command-Line**
```
Reading file: data.xlsx
Reading all sheets...
Found 3 sheet(s):
  - Sheet 'Sheet1': 500,000 rows
  - Sheet 'Sheet2': 300,000 rows
  - Sheet 'Sheet3': 200,000 rows
✓ Successfully read 1,000,000 total rows from 3 sheets in 45.23 seconds
```

## 💡 **Best Practices for Multi-Sheet Files**

### **File Organization**
- **Keep consistent structure** across all sheets
- **Use same column names** in every sheet
- **Avoid mixed data types** in the same column

### **Data Quality**
- **Check for duplicates** within sheets before merging
- **Ensure product_id** is unique across all sheets
- **Validate data format** in each sheet

### **Performance**
- **Larger files** will take longer to process
- **More sheets** = more processing time
- **Use command-line version** for very large multi-sheet files

## 🎉 **Benefits of Multi-Sheet Support**

1. **Complete Data Processing**: No more missing data from additional sheets
2. **Automatic Handling**: No manual sheet selection required
3. **Efficient Processing**: All data processed in one operation
4. **Data Integrity**: Maintains relationships across sheets
5. **Time Saving**: No need to manually combine sheets first

## 🔧 **Technical Details**

### **Memory Management**
- **Chunked processing** for large sheets
- **Efficient data types** to minimize memory usage
- **Garbage collection** during processing

### **Error Handling**
- **Sheet validation** ensures all sheets have required columns
- **Data consistency** checks across sheets
- **Graceful fallback** if individual sheets fail

### **Performance Optimization**
- **Parallel sheet reading** where possible
- **Optimized concatenation** for large datasets
- **Efficient duplicate removal** across all data

## 📞 **Need Help?**

### **Common Issues**
- **"Missing columns" error**: Check all sheets have same column names
- **"Sheet not found" error**: Verify sheet names exist in your files
- **"Memory error"**: Use command-line version for very large files

### **Getting Support**
1. **Check the logs** for detailed error messages
2. **Verify column structure** in all sheets
3. **Use command-line version** for debugging
4. **Review this guide** for best practices

## 🚀 **Ready to Use!**

Your XLSX Merger now handles multi-sheet files automatically:

- **Web App**: `start_web_app.py` - Upload and go!
- **Command Line**: `cli_merger.py` - Full control and debugging
- **No Configuration**: Multi-sheet support is enabled by default

**Start merging your multi-sheet Excel files today! 🎯**
