# 🚀 Quick Start Guide

## For Immediate Use

### Option 1: One-Click Launch (Recommended)
- **Double-click** `start_web_app.py` on any system
- The web app will automatically open in your browser
- No tkinter issues - works everywhere!

### Option 2: Platform-Specific
- **Windows**: Double-click `START_HERE.bat` or `start_web_app.py`
- **Mac**: Double-click `start_web_app.py` or run `./run_mac.sh`

### Option 3: Manual Launch
```bash
python start_web_app.py
```

## What You'll See

1. **Setup Phase**: Automatic installation of required packages
2. **Web Browser Opens**: Modern, beautiful interface at http://localhost:5000
3. **File Upload**: Drag & drop or click to select your XLSX files
4. **Merge Process**: One-click merging with progress tracking
5. **Download**: Get your merged CSV file with one click

## Expected File Format

Your XLSX files must contain these exact column names in **all sheets**:
- `product_id`
- `media_reward_type`
- `media_component_type`
- `media_reward_amount`
- `media_review_cap`
- `text_review_incentivised`
- `text_review_reward_type`
- `text_review_reward_amount`
- `text_review_cap`

**💡 Multi-Sheet Support**: The app automatically reads and merges all sheets/tabs from each Excel file!

## How It Works

1. **Combines** both XLSX files into one dataset
2. **Removes duplicates** based on `product_id` (keeps first occurrence)
3. **Exports** clean, deduplicated data to downloadable CSV
4. **Shows statistics** of the merge process

## Troubleshooting

- **"Python not found"**: Install Python from [python.org](https://python.org)
- **"Permission denied"**: Right-click → Run as Administrator (Windows) or Open (Mac)
- **"Missing columns"**: Check your XLSX files have all required columns
- **Browser doesn't open**: Navigate manually to http://localhost:5000
- **"tkinter error"**: Use `start_web_app.py` instead - no tkinter needed!

## Need Help?

- Check `README.md` for detailed documentation
- Review `INSTALL.md` for installation help
- The web app works on all systems - no GUI dependencies!
