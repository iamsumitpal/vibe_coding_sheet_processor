#!/usr/bin/env python3
"""
Command-line XLSX to CSV Merger for handling very large files.
This version has no row limits and provides detailed progress information.
"""

import pandas as pd
import argparse
import os
import sys
import time
from pathlib import Path

def read_excel_with_progress(file_path, sheet_name=None):
    """Read Excel file with multiple sheets and progress tracking."""
    print(f"Reading file: {file_path}")
    print("This may take a while for large files...")
    
    start_time = time.time()
    
    try:
        # Read Excel file - either all sheets or specific sheet
        if sheet_name is not None:
            print(f"Reading specific sheet: {sheet_name}")
            all_sheets = pd.read_excel(
                file_path,
                sheet_name=sheet_name,  # Read specific sheet
                engine='openpyxl',
                keep_default_na=False,  # Don't convert empty cells to NaN
                na_filter=False,        # Don't filter NA values
                dtype=str              # Read all columns as strings initially
            )
            # Convert single sheet to dict format for consistency
            all_sheets = {sheet_name: all_sheets}
        else:
            print("Reading all sheets...")
            all_sheets = pd.read_excel(
                file_path,
                sheet_name=None,  # Read all sheets
                engine='openpyxl',
                keep_default_na=False,  # Don't convert empty cells to NaN
                na_filter=False,        # Don't filter NA values
                dtype=str              # Read all columns as strings initially
            )
        
        # If only one sheet, convert to list format
        if not isinstance(all_sheets, dict):
            all_sheets = {0: all_sheets}
        
        # Combine all sheets into one dataframe
        combined_df = pd.DataFrame()
        total_rows = 0
        
        print(f"Found {len(all_sheets)} sheet(s):")
        for sheet_name, sheet_df in all_sheets.items():
            if len(sheet_df) > 0:  # Only process non-empty sheets
                print(f"  - Sheet '{sheet_name}': {len(sheet_df):,} rows")
                combined_df = pd.concat([combined_df, sheet_df], ignore_index=True)
                total_rows += len(sheet_df)
        
        read_time = time.time() - start_time
        print(f"✓ Successfully read {total_rows:,} total rows from {len(all_sheets)} sheets in {read_time:.2f} seconds")
        print(f"✓ File size: {os.path.getsize(file_path) / (1024*1024):.2f} MB")
        
        return combined_df
        
    except Exception as e:
        print(f"✗ Error reading file: {str(e)}")
        raise e

def validate_columns(df, filename, expected_columns):
    """Validate that the dataframe has all required columns."""
    print(f"Validating columns for {filename}...")
    
    missing_cols = set(expected_columns) - set(df.columns)
    if missing_cols:
        print(f"✗ Missing columns in {filename}: {', '.join(missing_cols)}")
        return False
    
    print(f"✓ All required columns present in {filename}")
    return True

def merge_dataframes(df1, df2, df1_name, df2_name):
    """Merge two dataframes efficiently."""
    print(f"\nMerging dataframes...")
    print(f"DataFrame 1 ({df1_name}): {len(df1):,} rows")
    print(f"DataFrame 2 ({df2_name}): {len(df2):,} rows")
    
    start_time = time.time()
    
    # Combine dataframes
    combined_df = pd.concat([df1, df2], ignore_index=True, sort=False)
    print(f"✓ Combined dataframe: {len(combined_df):,} rows")
    
    # Remove duplicates based on product_id
    print("Removing duplicates based on product_id...")
    initial_count = len(combined_df)
    
    combined_df = combined_df.drop_duplicates(subset=['product_id'], keep='first')
    
    final_count = len(combined_df)
    duplicates_removed = initial_count - final_count
    
    merge_time = time.time() - start_time
    
    print(f"✓ Duplicate removal completed in {merge_time:.2f} seconds")
    print(f"✓ Initial records: {initial_count:,}")
    print(f"✓ Final records: {final_count:,}")
    print(f"✓ Duplicates removed: {duplicates_removed:,}")
    
    return combined_df, initial_count, final_count, duplicates_removed

def save_to_csv(df, output_path):
    """Save dataframe to CSV with progress tracking."""
    print(f"\nSaving to CSV: {output_path}")
    
    start_time = time.time()
    
    # Use optimized CSV writing
    df.to_csv(
        output_path, 
        index=False, 
        encoding='utf-8',
        chunksize=50000  # Write in chunks for large files
    )
    
    save_time = time.time() - start_time
    file_size = os.path.getsize(output_path) / (1024*1024)
    
    print(f"✓ CSV saved successfully in {save_time:.2f} seconds")
    print(f"✓ Output file size: {file_size:.2f} MB")
    
    return file_size

def main():
    """Main function."""
    parser = argparse.ArgumentParser(
        description='Merge two XLSX files into a single CSV with duplicate removal',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli_merger.py file1.xlsx file2.xlsx output.csv
  python cli_merger.py -s "Sheet1" file1.xlsx file2.xlsx output.csv
        """
    )
    
    parser.add_argument('file1', help='First XLSX file path')
    parser.add_argument('file2', help='Second XLSX file path')
    parser.add_argument('output', help='Output CSV file path')
    parser.add_argument('-s', '--sheet', default=None, help='Specific sheet name or index (default: all sheets)')
    parser.add_argument('--no-validate', action='store_true', help='Skip column validation')
    
    args = parser.parse_args()
    
    # Expected columns
    expected_columns = [
        'product_id', 'media_reward_type', 'media_component_type', 
        'media_reward_amount', 'media_review_cap', 'text_review_incentivised',
        'text_review_reward_type', 'text_review_reward_amount', 'text_review_cap'
    ]
    
    print("=" * 80)
    print("XLSX to CSV Merger - Command Line Version")
    print("Optimized for handling very large files")
    print("=" * 80)
    
    # Check if input files exist
    if not os.path.exists(args.file1):
        print(f"✗ Error: File 1 not found: {args.file1}")
        sys.exit(1)
    
    if not os.path.exists(args.file2):
        print(f"✗ Error: File 2 not found: {args.file2}")
        sys.exit(1)
    
    # Check if output directory exists
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"✓ Created output directory: {output_dir}")
    
    try:
        total_start_time = time.time()
        
        # Read first file
        print(f"\n{'='*50}")
        df1 = read_excel_with_progress(args.file1, args.sheet)
        
        # Read second file
        print(f"\n{'='*50}")
        df2 = read_excel_with_progress(args.file2, args.sheet)
        
        # Validate columns if requested
        if not args.no_validate:
            print(f"\n{'='*50}")
            if not validate_columns(df1, os.path.basename(args.file1), expected_columns):
                sys.exit(1)
            if not validate_columns(df2, os.path.basename(args.file2), expected_columns):
                sys.exit(1)
        
        # Merge dataframes
        print(f"\n{'='*50}")
        combined_df, initial_count, final_count, duplicates_removed = merge_dataframes(
            df1, df2, 
            os.path.basename(args.file1), 
            os.path.basename(args.file2)
        )
        
        # Save to CSV
        print(f"\n{'='*50}")
        file_size = save_to_csv(combined_df, args.output)
        
        # Final summary
        total_time = time.time() - total_start_time
        
        print(f"\n{'='*80}")
        print("MERGE COMPLETED SUCCESSFULLY!")
        print(f"{'='*80}")
        print(f"Total processing time: {total_time:.2f} seconds")
        print(f"Input files processed: {len(df1):,} + {len(df2):,} = {len(df1) + len(df2):,} rows")
        print(f"Output file: {args.output}")
        print(f"Output file size: {file_size:.2f} MB")
        print(f"Duplicates removed: {duplicates_removed:,}")
        print(f"Final record count: {final_count:,}")
        print(f"{'='*80}")
        
    except KeyboardInterrupt:
        print("\n\n✗ Operation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
