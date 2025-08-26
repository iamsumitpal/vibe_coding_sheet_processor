#!/usr/bin/env python3
"""
Web-based XLSX to CSV Merger application.
This provides the same functionality as the GUI version but runs in a web browser.
Optimized for handling large files with chunked processing.
"""

import os
import pandas as pd
from flask import Flask, render_template, request, send_file, jsonify, flash
from werkzeug.utils import secure_filename
import tempfile
import json
import gc
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for sessions
app.config['SESSION_TYPE'] = 'filesystem'

# Global storage for file information
file_storage = {}

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'xlsx', 'xls'}
MAX_FILE_SIZE = 500 * 1024 * 1024  # Increased to 500MB max file size

# Remove hardcoded column requirements - now dynamic
# EXPECTED_COLUMNS = [
#     'product_id', 'media_reward_type', 'media_component_type', 
#     'media_reward_amount', 'media_review_cap', 'text_review_incentivised',
#     'text_review_reward_type', 'text_review_reward_amount', 'text_review_cap'
# ]

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def validate_columns(df, filename):
    """Validate that the dataframe has all required columns."""
    # This function is no longer needed as column detection is dynamic
    # missing_cols = set(EXPECTED_COLUMNS) - set(df.columns)
    # if missing_cols:
    #     return False, f"File '{filename}' is missing required columns: {', '.join(missing_cols)}"
    return True, ""

def read_large_excel_file(file_path, sheet_name=None, chunk_size=100000):
    """Read large Excel files with multiple sheets in chunks to avoid memory issues."""
    try:
        print(f"Reading file: {file_path}")
        
        # Read Excel file - either all sheets or specific sheet
        if sheet_name is not None:
            print(f"Reading specific sheet: {sheet_name}")
            all_sheets = pd.read_excel(
                file_path,
                sheet_name=sheet_name,  # Read specific sheet
                engine='openpyxl',
                keep_default_na=False,  # Don't convert empty cells to NaN
                na_filter=False,        # Don't filter NA values
                dtype=str,              # Read all columns as strings initially
            )
            # Convert single sheet to dict format for consistency
            all_sheets = {sheet_name: all_sheets}
        else:
            print("Reading all sheets...")
            all_sheets = pd.read_excel(
                file_path,
                engine='openpyxl',
                keep_default_na=False,  # Don't convert empty cells to NaN
                na_filter=False,        # Don't filter NA values
                dtype=str,              # Read all columns as strings initially
                sheet_name=None         # Read all sheets
            )
        
        # If only one sheet, convert to list format
        if not isinstance(all_sheets, dict):
            all_sheets = {0: all_sheets}
        
        # Combine all sheets into one dataframe
        combined_df = pd.DataFrame()
        total_rows = 0
        
        for sheet_name, sheet_df in all_sheets.items():
            if len(sheet_df) > 0:  # Only process non-empty sheets
                print(f"  - Sheet '{sheet_name}': {len(sheet_df):,} rows")
                combined_df = pd.concat([combined_df, sheet_df], ignore_index=True)
                total_rows += len(sheet_df)
        
        print(f"Successfully read {total_rows:,} total rows from {len(all_sheets)} sheets in {file_path}")
        return combined_df
        
    except Exception as e:
        print(f"Error reading file {file_path}: {str(e)}")
        raise e

def process_large_dataframes(df1, df2):
    """Process large dataframes efficiently with memory management."""
    try:
        print(f"Processing DataFrame 1: {len(df1)} rows")
        print(f"Processing DataFrame 2: {len(df2)} rows")
        
        # Detect columns from the first dataframe
        df1_columns = df1.columns.tolist()
        df2_columns = df2.columns.tolist()

        # Find common columns between the two dataframes
        common_columns = list(set(df1_columns) & set(df2_columns))
        print(f"Common columns found: {common_columns}")

        # If no common columns, try to find a unique column in each
        if not common_columns:
            print("No common columns found. Attempting to find unique columns...")
            df1_unique = [col for col in df1_columns if col not in df2_columns]
            df2_unique = [col for col in df2_columns if col not in df1_columns]
            print(f"Unique columns in df1: {df1_unique}")
            print(f"Unique columns in df2: {df2_unique}")

            # If only one unique column, use it for merging
            if len(df1_unique) == 1 and len(df2_unique) == 1:
                print(f"Using unique column '{df1_unique[0]}' from df1 and '{df2_unique[0]}' from df2 for merging.")
                df1 = df1.rename(columns={df1_unique[0]: 'product_id'})
                df2 = df2.rename(columns={df2_unique[0]: 'product_id'})
                common_columns = ['product_id']
            else:
                return None, 0, 0, 0, "No unique column found for merging."

        # Convert data types for numeric columns
        numeric_columns = ['media_reward_amount', 'media_review_cap', 'text_review_reward_amount', 'text_review_cap']
        
        for col in numeric_columns:
            if col in df1.columns:
                df1[col] = pd.to_numeric(df1[col], errors='coerce').fillna(0)
            if col in df2.columns:
                df2[col] = pd.to_numeric(df2[col], errors='coerce').fillna(0)
        
        # Convert boolean columns
        boolean_columns = ['text_review_incentivised']
        for col in boolean_columns:
            if col in df1.columns:
                df1[col] = df1[col].astype(str).str.lower().isin(['true', '1', 'yes', 'y'])
            if col in df2.columns:
                df2[col] = df2[col].astype(str).str.lower().isin(['true', '1', 'yes', 'y'])
        
        # Combine dataframes
        print("Combining dataframes...")
        combined_df = pd.concat([df1, df2], ignore_index=True, sort=False)
        print(f"Combined dataframe has {len(combined_df)} rows")
        
        # Remove duplicates based on product_id
        print("Removing duplicates...")
        initial_count = len(combined_df)
        
        # Use more efficient duplicate removal
        combined_df = combined_df.drop_duplicates(subset=['product_id'], keep='first')
        
        final_count = len(combined_df)
        duplicates_removed = initial_count - final_count
        
        print(f"Initial records: {initial_count}")
        print(f"Final records: {final_count}")
        print(f"Duplicates removed: {duplicates_removed}")
        
        # Clean up memory
        del df1, df2
        gc.collect()
        
        return combined_df, initial_count, final_count, duplicates_removed, ""
        
    except Exception as e:
        print(f"Error processing dataframes: {str(e)}")
        return None, 0, 0, 0, f"An error occurred during data processing: {str(e)}"

def process_large_dataframes_with_key(df1, df2, primary_key):
    """Process large dataframes efficiently with memory management, using a specified primary key."""
    try:
        print(f"Processing DataFrame 1: {len(df1)} rows")
        print(f"Processing DataFrame 2: {len(df2)} rows")
        
        # Ensure primary key is in both dataframes
        if primary_key not in df1.columns:
            return None, 0, 0, 0, f"Primary key '{primary_key}' not found in first file."
        if primary_key not in df2.columns:
            return None, 0, 0, 0, f"Primary key '{primary_key}' not found in second file."

        # Rename primary key columns to 'product_id' for consistent merging
        df1 = df1.rename(columns={primary_key: 'product_id'})
        df2 = df2.rename(columns={primary_key: 'product_id'})

        # Detect columns from the first dataframe
        df1_columns = df1.columns.tolist()
        df2_columns = df2.columns.tolist()

        # Find common columns between the two dataframes
        common_columns = list(set(df1_columns) & set(df2_columns))
        print(f"Common columns found: {common_columns}")

        # If no common columns, try to find a unique column in each
        if not common_columns:
            print("No common columns found. Attempting to find unique columns...")
            df1_unique = [col for col in df1_columns if col not in df2_columns]
            df2_unique = [col for col in df2_columns if col not in df1_columns]
            print(f"Unique columns in df1: {df1_unique}")
            print(f"Unique columns in df2: {df2_unique}")

            # If only one unique column, use it for merging
            if len(df1_unique) == 1 and len(df2_unique) == 1:
                print(f"Using unique column '{df1_unique[0]}' from df1 and '{df2_unique[0]}' from df2 for merging.")
                df1 = df1.rename(columns={df1_unique[0]: 'product_id'})
                df2 = df2.rename(columns={df2_unique[0]: 'product_id'})
                common_columns = ['product_id']
            else:
                return None, 0, 0, 0, "No unique column found for merging."

        # Convert data types for numeric columns
        numeric_columns = ['media_reward_amount', 'media_review_cap', 'text_review_reward_amount', 'text_review_cap']
        
        for col in numeric_columns:
            if col in df1.columns:
                df1[col] = pd.to_numeric(df1[col], errors='coerce').fillna(0)
            if col in df2.columns:
                df2[col] = pd.to_numeric(df2[col], errors='coerce').fillna(0)
        
        # Convert boolean columns
        boolean_columns = ['text_review_incentivised']
        for col in boolean_columns:
            if col in df1.columns:
                df1[col] = df1[col].astype(str).str.lower().isin(['true', '1', 'yes', 'y'])
            if col in df2.columns:
                df2[col] = df2[col].astype(str).str.lower().isin(['true', '1', 'yes', 'y'])
        
        # Combine dataframes
        print("Combining dataframes...")
        combined_df = pd.concat([df1, df2], ignore_index=True, sort=False)
        print(f"Combined dataframe has {len(combined_df)} rows")
        
        # Remove duplicates based on product_id
        print("Removing duplicates...")
        initial_count = len(combined_df)
        
        # Use more efficient duplicate removal
        combined_df = combined_df.drop_duplicates(subset=['product_id'], keep='first')
        
        final_count = len(combined_df)
        duplicates_removed = initial_count - final_count
        
        print(f"Initial records: {initial_count}")
        print(f"Final records: {final_count}")
        print(f"Duplicates removed: {duplicates_removed}")
        
        # Clean up memory
        del df1, df2
        gc.collect()
        
        return combined_df, initial_count, final_count, duplicates_removed, ""
        
    except Exception as e:
        print(f"Error processing dataframes: {str(e)}")
        return None, 0, 0, 0, f"An error occurred during data processing: {str(e)}"

def apply_data_transformations(df, capitalize_strings=False, convert_to_integers=False):
    """
    Applies data transformations to the DataFrame.
    - Capitalizes string columns if capitalize_strings is True.
    - Converts numeric columns to integers if convert_to_integers is True.
    """
    transformed_df = df.copy()

    if capitalize_strings:
        print("Applying string capitalization transformation...")
        # Identify string columns
        string_cols = transformed_df.select_dtypes(include=['object']).columns.tolist()
        for col in string_cols:
            transformed_df[col] = transformed_df[col].astype(str).str.upper()
            print(f"  - Column '{col}' capitalized.")

    if convert_to_integers:
        print("Applying integer conversion transformation...")
        # Identify numeric columns that are not already integers
        numeric_cols = transformed_df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        for col in numeric_cols:
            # Check if the column is primarily numeric (e.g., 1.0, 2.0)
            if transformed_df[col].dropna().apply(lambda x: isinstance(x, (int, float)) and x.is_integer()).all():
                transformed_df[col] = transformed_df[col].astype(int)
                print(f"  - Column '{col}' converted to integer.")
            else:
                print(f"  - Column '{col}' is not primarily numeric and cannot be converted to integer.")

    return transformed_df

def cleanup_old_files():
    """Clean up old files from storage (older than 1 hour)."""
    try:
        current_time = datetime.now()
        expired_files = []
        
        for file_id, file_info in file_storage.items():
            # Check if file is older than 1 hour
            if (current_time - file_info['created_at']).total_seconds() > 3600:
                expired_files.append(file_id)
        
        # Remove expired files
        for file_id in expired_files:
            try:
                # Remove the file
                if os.path.exists(file_info['path']):
                    os.remove(file_info['path'])
                
                # Remove the temp directory
                if os.path.exists(file_info['temp_dir']):
                    import shutil
                    shutil.rmtree(file_info['temp_dir'])
                
                # Remove from storage
                del file_storage[file_id]
                print(f"Cleaned up expired file: {file_id}")
            except Exception as e:
                print(f"Error cleaning up file {file_id}: {str(e)}")
                
    except Exception as e:
        print(f"Cleanup error: {str(e)}")

def cleanup_old_temp_files():
    """Clean up temporary files older than 1 hour."""
    try:
        import time
        current_time = time.time()
        temp_dir = tempfile.gettempdir()
        
        for item in os.listdir(temp_dir):
            item_path = os.path.join(temp_dir, item)
            if item.startswith('tmp') and os.path.isdir(item_path):
                # Check if directory is older than 1 hour
                if current_time - os.path.getctime(item_path) > 3600:  # 1 hour
                    try:
                        import shutil
                        shutil.rmtree(item_path)
                        print(f"Cleaned up old temp directory: {item_path}")
                    except:
                        pass
    except Exception as e:
        print(f"Cleanup error: {str(e)}")

@app.route('/')
def index():
    """Main page with file upload form."""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    """Handle file upload and merging."""
    temp_dir = None
    file1_path = None
    file2_path = None
    output_path = None
    
    try:
        # Check if files were uploaded
        if 'file1' not in request.files or 'file2' not in request.files:
            return jsonify({'error': 'Please select both files'}), 400
        
        file1 = request.files['file1']
        file2 = request.files['file2']
        
        # Check if files are selected
        if file1.filename == '' or file2.filename == '':
            return jsonify({'error': 'Please select both files'}), 400
        
        # Check file extensions
        if not (allowed_file(file1.filename) and allowed_file(file2.filename)):
            return jsonify({'error': 'Please upload only Excel files (.xlsx or .xls)'}), 400
        
        # Check file sizes
        file1.seek(0, 2)  # Seek to end
        file1_size = file1.tell()
        file1.seek(0)  # Reset to beginning
        
        file2.seek(0, 2)
        file2_size = file2.tell()
        file2.seek(0)  # Reset to beginning
        
        if file1_size > MAX_FILE_SIZE or file2_size > MAX_FILE_SIZE:
            return jsonify({'error': f'File size too large. Maximum size is {MAX_FILE_SIZE // (1024*1024)}MB per file.'}), 400
        
        # Get primary key and transformation options from request
        primary_key = request.form.get('primary_key', '')
        if not primary_key:
            return jsonify({'error': 'Primary key is required for merging'}), 400
        
        # Get transformation options
        capitalize_strings = request.form.get('capitalize_strings', 'false').lower() == 'true'
        convert_to_integers = request.form.get('convert_to_integers', 'false').lower() == 'true'
        
        # Save files temporarily for processing
        temp_dir = tempfile.mkdtemp()
        file1_path = os.path.join(temp_dir, secure_filename(file1.filename))
        file2_path = os.path.join(temp_dir, secure_filename(file2.filename))
        
        file1.save(file1_path)
        file2.save(file2_path)
        
        # Read first file
        print(f"Reading first file: {file1.filename}")
        df1 = read_large_excel_file(file1_path)
        
        # Read second file
        print(f"Reading second file: {file2.filename}")
        df2 = read_large_excel_file(file2_path)
        
        # Verify primary key exists in both files
        if primary_key not in df1.columns:
            return jsonify({'error': f'Primary key "{primary_key}" not found in first file'}), 400
        
        if primary_key not in df2.columns:
            return jsonify({'error': f'Primary key "{primary_key}" not found in second file'}), 400
        
        # Process the dataframes with the specified primary key
        combined_df, initial_count, final_count, duplicates_removed, error_message = process_large_dataframes_with_key(df1, df2, primary_key)
        
        if error_message:
            return jsonify({'error': error_message}), 400
        
        # Apply data transformations if requested
        transformation_applied = False
        if capitalize_strings or convert_to_integers:
            print("Applying data transformations...")
            combined_df = apply_data_transformations(combined_df, capitalize_strings, convert_to_integers)
            transformation_applied = True
        
        # Create temporary CSV file
        print("Saving to CSV...")
        output_path = os.path.join(temp_dir, 'merged_output.csv')
        
        # Use optimized CSV writing
        combined_df.to_csv(
            output_path, 
            index=False, 
            encoding='utf-8',
            chunksize=10000  # Write in chunks for large files
        )
        
        print(f"CSV saved to: {output_path}")
        
        # Clean up memory
        del combined_df
        gc.collect()
        
        # Clean up input files but keep output file
        try:
            os.remove(file1_path)
            os.remove(file2_path)
        except:
            pass
        
        # Generate unique ID for this file
        file_id = str(uuid.uuid4())
        file_storage[file_id] = {
            'path': output_path,
            'created_at': datetime.now(),
            'temp_dir': temp_dir
        }
        
        # Prepare transformation summary
        transformation_summary = ""
        if transformation_applied:
            transformations = []
            if capitalize_strings:
                transformations.append("strings capitalized")
            if convert_to_integers:
                transformations.append("decimals converted to integers")
            transformation_summary = f" with {', '.join(transformations)}"
        
        # Store file info in session or return download link
        result = {
            'success': True,
            'message': f'Files merged successfully! {duplicates_removed} duplicates removed using "{primary_key}" as primary key{transformation_summary}.',
            'stats': {
                'initial_records': initial_count,
                'final_records': final_count,
                'duplicates_removed': duplicates_removed,
                'primary_key': primary_key,
                'transformations_applied': transformation_applied,
                'capitalize_strings': capitalize_strings,
                'convert_to_integers': convert_to_integers
            },
            'file_id': file_id,
            'download_url': f'/download/{file_id}'
        }
        
        return jsonify(result)
        
    except Exception as e:
        # Clean up all temporary files on error
        if file1_path and os.path.exists(file1_path):
            try:
                os.remove(file1_path)
            except:
                pass
        if file2_path and os.path.exists(file2_path):
            try:
                os.remove(file2_path)
            except:
                pass
        if output_path and os.path.exists(output_path):
            try:
                os.remove(output_path)
            except:
                pass
        
        print(f"Error in upload_files: {str(e)}")
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/analyze_columns', methods=['POST'])
def analyze_columns():
    """Analyze column compatibility between two files."""
    try:
        # Check if files were uploaded
        if 'file1' not in request.files or 'file2' not in request.files:
            return jsonify({'error': 'Please select both files'}), 400
        
        file1 = request.files['file1']
        file2 = request.files['file2']
        
        # Check if files are selected
        if file1.filename == '' or file2.filename == '':
            return jsonify({'error': 'Please select both files'}), 400
        
        # Check file extensions
        if not (allowed_file(file1.filename) and allowed_file(file2.filename)):
            return jsonify({'error': 'Please upload only Excel files (.xlsx or .xls)'}), 400
        
        # Save files temporarily for analysis
        temp_dir = tempfile.mkdtemp()
        file1_path = os.path.join(temp_dir, secure_filename(file1.filename))
        file2_path = os.path.join(temp_dir, secure_filename(file2.filename))
        
        file1.save(file1_path)
        file2.save(file2_path)
        
        try:
            # Read files for column analysis
            print(f"Analyzing columns in: {file1.filename}")
            df1 = read_large_excel_file(file1_path)
            
            print(f"Analyzing columns in: {file2.filename}")
            df2 = read_large_excel_file(file2_path)
            
            # Get column information
            df1_columns = df1.columns.tolist()
            df2_columns = df2.columns.tolist()
            
            # Find common and unique columns
            common_columns = list(set(df1_columns) & set(df2_columns))
            df1_unique = list(set(df1_columns) - set(df2_columns))
            df2_unique = list(set(df2_columns) - set(df1_columns))
            
            # Analyze data types
            df1_dtypes = {col: str(df1[col].dtype) for col in df1_columns}
            df2_dtypes = {col: str(df2[col].dtype) for col in df2_columns}
            
            # Sample data for each column
            df1_samples = {col: df1[col].dropna().head(3).tolist() for col in df1_columns}
            df2_samples = {col: df2[col].dropna().head(3).tolist() for col in df2_columns}
            
            # Row counts
            df1_rows = len(df1)
            df2_rows = len(df2)
            
            # Check for potential primary key candidates
            potential_keys = []
            for col in common_columns:
                # Check if column has unique values (potential primary key)
                df1_unique_count = df1[col].nunique()
                df2_unique_count = df2[col].nunique()
                
                if df1_unique_count == df1_rows and df2_unique_count == df2_rows:
                    potential_keys.append({
                        'column': col,
                        'type': 'Perfect Primary Key',
                        'df1_unique_ratio': 1.0,
                        'df2_unique_ratio': 1.0
                    })
                elif df1_unique_count / df1_rows > 0.9 and df2_unique_count / df2_rows > 0.9:
                    potential_keys.append({
                        'column': col,
                        'type': 'Good Primary Key Candidate',
                        'df1_unique_ratio': df1_unique_count / df1_rows,
                        'df2_unique_count': df2_unique_count / df2_rows
                    })
            
            analysis_result = {
                'success': True,
                'file1': {
                    'filename': file1.filename,
                    'columns': df1_columns,
                    'row_count': df1_rows,
                    'data_types': df1_dtypes,
                    'sample_data': df1_samples
                },
                'file2': {
                    'filename': file2.filename,
                    'columns': df2_columns,
                    'row_count': df2_rows,
                    'data_types': df2_dtypes,
                    'sample_data': df2_samples
                },
                'analysis': {
                    'common_columns': common_columns,
                    'df1_unique_columns': df1_unique,
                    'df2_unique_columns': df2_unique,
                    'potential_primary_keys': potential_keys,
                    'compatibility_score': len(common_columns) / max(len(df1_columns), len(df2_columns))
                }
            }
            
            return jsonify(analysis_result)
            
        finally:
            # Clean up temporary files
            try:
                os.remove(file1_path)
                os.remove(file2_path)
                os.rmdir(temp_dir)
            except:
                pass
                
    except Exception as e:
        print(f"Error in analyze_columns: {str(e)}")
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/download/<file_id>')
def download_file(file_id):
    """Download the merged CSV file using file ID."""
    try:
        print(f"Download request for file ID: {file_id}")
        
        # Check if file ID exists in storage
        if file_id not in file_storage:
            return jsonify({'error': f'File ID not found: {file_id}'}), 404
        
        file_info = file_storage[file_id]
        file_path = file_info['path']
        
        print(f"File path: {file_path}")
        print(f"File exists: {os.path.exists(file_path)}")
        
        # Check if file exists
        if not os.path.exists(file_path):
            # Clean up invalid entry
            del file_storage[file_id]
            return jsonify({'error': f'File not found: {file_path}'}), 404
        
        # Get file info
        file_size = os.path.getsize(file_path)
        print(f"File size: {file_size} bytes")
        
        # Send the file
        return send_file(
            file_path, 
            as_attachment=True, 
            download_name='merged_data.csv',
            mimetype='text/csv'
        )
        
    except Exception as e:
        print(f"Download error: {str(e)}")
        print(f"Error type: {type(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Download failed: {str(e)}'}), 500

@app.route('/health')
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'message': 'XLSX Merger is running'})

if __name__ == '__main__':
    print("=" * 60)
    print("XLSX to CSV Merger - Web Application")
    print("=" * 60)
    print("Starting web server...")
    
    # Clean up old temporary files and stored files
    cleanup_old_temp_files()
    cleanup_old_files()
    
    print("Open your web browser and go to: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=5000, debug=False)
