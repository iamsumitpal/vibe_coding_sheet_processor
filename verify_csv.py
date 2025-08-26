#!/usr/bin/env python3
"""
Script to verify CSV output files and show detailed information.
This will help confirm that all rows were processed correctly.
"""

import pandas as pd
import os
import sys

def verify_csv(csv_path):
    """Verify a CSV file and show detailed information."""
    if not os.path.exists(csv_path):
        print(f"❌ Error: File not found: {csv_path}")
        return
    
    print("=" * 80)
    print("CSV FILE VERIFICATION")
    print("=" * 80)
    
    try:
        # Read the CSV file
        print(f"Reading CSV file: {csv_path}")
        print("This may take a moment for large files...")
        
        # Get file size first
        file_size = os.path.getsize(csv_path) / (1024 * 1024)  # MB
        print(f"File size: {file_size:.2f} MB")
        
        # Read the CSV
        df = pd.read_csv(csv_path)
        
        print(f"\n✅ SUCCESSFULLY READ CSV FILE!")
        print(f"Total rows: {len(df):,}")
        print(f"Total columns: {len(df.columns)}")
        
        # Show column information
        print(f"\nColumns found:")
        for i, col in enumerate(df.columns, 1):
            print(f"  {i:2d}. {col}")
        
        # Show first few rows
        print(f"\nFirst 5 rows:")
        print(df.head().to_string())
        
        # Show last few rows
        print(f"\nLast 5 rows:")
        print(df.tail().to_string())
        
        # Show some statistics
        print(f"\nRow count verification:")
        print(f"  - First row index: {df.index[0]}")
        print(f"  - Last row index: {df.index[-1]}")
        print(f"  - Total rows: {len(df):,}")
        
        # Check for any missing data
        print(f"\nData quality check:")
        for col in df.columns:
            missing = df[col].isna().sum()
            if missing > 0:
                print(f"  - {col}: {missing:,} missing values")
            else:
                print(f"  - {col}: No missing values")
        
        # Show unique product_ids count
        if 'product_id' in df.columns:
            unique_products = df['product_id'].nunique()
            print(f"\nProduct ID analysis:")
            print(f"  - Unique product IDs: {unique_products:,}")
            print(f"  - Total rows: {len(df):,}")
            print(f"  - Duplicates removed: {len(df) - unique_products:,}")
        
        print("\n" + "=" * 80)
        print("VERIFICATION COMPLETE!")
        print("=" * 80)
        
    except Exception as e:
        print(f"❌ Error reading CSV: {str(e)}")
        return False
    
    return True

def main():
    """Main function."""
    if len(sys.argv) != 2:
        print("Usage: python verify_csv.py <csv_file_path>")
        print("\nExample:")
        print("  python verify_csv.py merged_output.csv")
        print("  python verify_csv.py /path/to/your/output.csv")
        return
    
    csv_path = sys.argv[1]
    verify_csv(csv_path)

if __name__ == "__main__":
    main()
