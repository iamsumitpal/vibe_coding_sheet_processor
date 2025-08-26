import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os
from pathlib import Path
import threading

class XLSXMergerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("XLSX to CSV Merger")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # File paths
        self.file1_path = tk.StringVar()
        self.file2_path = tk.StringVar()
        self.output_path = tk.StringVar()
        
        # Expected columns
        self.expected_columns = [
            'product_id', 'media_reward_type', 'media_component_type', 
            'media_reward_amount', 'media_review_cap', 'text_review_incentivised',
            'text_review_reward_type', 'text_review_reward_amount', 'text_review_cap'
        ]
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="XLSX to CSV Merger", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Description
        desc_label = ttk.Label(main_frame, 
                              text="Merge two XLSX files into a single CSV file.\nDuplicate entries based on 'product_id' will be removed.",
                              font=("Arial", 10))
        desc_label.grid(row=1, column=0, columnspan=3, pady=(0, 20))
        
        # File 1 selection
        ttk.Label(main_frame, text="First XLSX File:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.file1_path, width=50).grid(row=2, column=1, padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_file1).grid(row=2, column=2, pady=5)
        
        # File 2 selection
        ttk.Label(main_frame, text="Second XLSX File:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.file2_path, width=50).grid(row=3, column=1, padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_file2).grid(row=3, column=2, pady=5)
        
        # Output file selection
        ttk.Label(main_frame, text="Output CSV File:").grid(row=4, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_path, width=50).grid(row=4, column=1, padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_output).grid(row=4, column=2, pady=5)
        
        # Expected columns info
        columns_frame = ttk.LabelFrame(main_frame, text="Expected Columns", padding="10")
        columns_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=20)
        
        columns_text = ", ".join(self.expected_columns)
        ttk.Label(columns_frame, text=columns_text, font=("Courier", 9)).pack()
        
        # Merge button
        self.merge_button = ttk.Button(main_frame, text="Merge Files", 
                                      command=self.merge_files, style="Accent.TButton")
        self.merge_button.grid(row=6, column=0, columnspan=3, pady=20)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready to merge files", 
                                     font=("Arial", 10))
        self.status_label.grid(row=8, column=0, columnspan=3, pady=5)
        
        # Configure grid weights
        main_frame.columnconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
    def browse_file1(self):
        filename = filedialog.askopenfilename(
            title="Select First XLSX File",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
        )
        if filename:
            self.file1_path.set(filename)
            
    def browse_file2(self):
        filename = filedialog.askopenfilename(
            title="Select Second XLSX File",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
        )
        if filename:
            self.file2_path.set(filename)
            
    def browse_output(self):
        filename = filedialog.asksaveasfilename(
            title="Save CSV File As",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.output_path.set(filename)
            
    def validate_files(self):
        if not self.file1_path.get():
            messagebox.showerror("Error", "Please select the first XLSX file")
            return False
        if not self.file2_path.get():
            messagebox.showerror("Error", "Please select the second XLSX file")
            return False
        if not self.output_path.get():
            messagebox.showerror("Error", "Please select an output CSV file")
            return False
        return True
        
    def merge_files(self):
        if not self.validate_files():
            return
            
        # Disable UI during processing
        self.merge_button.config(state='disabled')
        self.progress.start()
        self.status_label.config(text="Processing files...")
        
        # Run merge in separate thread to keep UI responsive
        thread = threading.Thread(target=self._merge_files_thread)
        thread.daemon = True
        thread.start()
        
    def _merge_files_thread(self):
        try:
            # Read first file
            self.root.after(0, lambda: self.status_label.config(text="Reading first file..."))
            df1 = pd.read_excel(self.file1_path.get())
            
            # Read second file
            self.root.after(0, lambda: self.status_label.config(text="Reading second file..."))
            df2 = pd.read_excel(self.file2_path.get())
            
            # Validate columns
            self.root.after(0, lambda: self.status_label.config(text="Validating columns..."))
            missing_cols1 = set(self.expected_columns) - set(df1.columns)
            missing_cols2 = set(self.expected_columns) - set(df2.columns)
            
            if missing_cols1 or missing_cols2:
                error_msg = "Missing columns:\n"
                if missing_cols1:
                    error_msg += f"File 1: {', '.join(missing_cols1)}\n"
                if missing_cols2:
                    error_msg += f"File 2: {', '.join(missing_cols2)}"
                self.root.after(0, lambda: messagebox.showerror("Error", error_msg))
                return
                
            # Combine dataframes
            self.root.after(0, lambda: self.status_label.config(text="Combining data..."))
            combined_df = pd.concat([df1, df2], ignore_index=True)
            
            # Remove duplicates based on product_id
            self.root.after(0, lambda: self.status_label.config(text="Removing duplicates..."))
            initial_count = len(combined_df)
            combined_df = combined_df.drop_duplicates(subset=['product_id'], keep='first')
            final_count = len(combined_df)
            duplicates_removed = initial_count - final_count
            
            # Save to CSV
            self.root.after(0, lambda: self.status_label.config(text="Saving CSV file..."))
            combined_df.to_csv(self.output_path.get(), index=False)
            
            # Show success message
            success_msg = f"Files merged successfully!\n\n"
            success_msg += f"Initial records: {initial_count}\n"
            success_msg += f"Final records: {final_count}\n"
            success_msg += f"Duplicates removed: {duplicates_removed}\n\n"
            success_msg += f"Output saved to: {self.output_path.get()}"
            
            self.root.after(0, lambda: messagebox.showinfo("Success", success_msg))
            self.root.after(0, lambda: self.status_label.config(text="Merge completed successfully!"))
            
        except Exception as e:
            error_msg = f"An error occurred:\n{str(e)}"
            self.root.after(0, lambda: messagebox.showerror("Error", error_msg))
            self.root.after(0, lambda: self.status_label.config(text="Error occurred during merge"))
            
        finally:
            # Re-enable UI
            self.root.after(0, lambda: self.progress.stop())
            self.root.after(0, lambda: self.merge_button.config(state='normal'))

def main():
    root = tk.Tk()
    app = XLSXMergerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
