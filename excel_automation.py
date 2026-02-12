"""
Excel Data Processor
Simple tool to automate Excel file processing tasks
"""

import pandas as pd
from pathlib import Path

class ExcelProcessor:
    """Process and clean Excel files with common operations"""
    
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.df = None
        
    def load_data(self):
        """Load Excel file into DataFrame"""
        try:
            self.df = pd.read_excel(self.file_path)
            print(f"✓ Loaded {len(self.df)} rows from {self.file_path.name}")
            return True
        except Exception as e:
            print(f"✗ Error loading file: {e}")
            return False
    
    def remove_duplicates(self, column=None):
        """Remove duplicate rows based on column or all columns"""
        if self.df is None:
            print("✗ No data loaded")
            return
        
        before = len(self.df)
        if column:
            self.df = self.df.drop_duplicates(subset=[column])
        else:
            self.df = self.df.drop_duplicates()
        after = len(self.df)
        print(f"✓ Removed {before - after} duplicate rows")
    
    def remove_empty_rows(self):
        """Remove rows where all values are empty"""
        if self.df is None:
            print("✗ No data loaded")
            return
        
        before = len(self.df)
        self.df = self.df.dropna(how='all')
        after = len(self.df)
        print(f"✓ Removed {before - after} empty rows")
    
    def fill_missing_values(self, column, fill_value):
        """Fill missing values in a specific column"""
        if self.df is None:
            print("✗ No data loaded")
            return
        
        if column not in self.df.columns:
            print(f"✗ Column '{column}' not found")
            return
        
        self.df[column] = self.df[column].fillna(fill_value)
        print(f"✓ Filled missing values in '{column}' with '{fill_value}'")
    
    def filter_data(self, column, value):
        """Filter data by column value"""
        if self.df is None:
            print("✗ No data loaded")
            return
        
        if column not in self.df.columns:
            print(f"✗ Column '{column}' not found")
            return
        
        before = len(self.df)
        self.df = self.df[self.df[column] == value]
        after = len(self.df)
        print(f"✓ Filtered to {after} rows (removed {before - after})")
    
    def save_data(self, output_path):
        """Save processed data to new Excel file"""
        if self.df is None:
            print("✗ No data to save")
            return
        
        try:
            self.df.to_excel(output_path, index=False)
            print(f"✓ Saved to {output_path}")
        except Exception as e:
            print(f"✗ Error saving file: {e}")
    
    def show_summary(self):
        """Display data summary"""
        if self.df is None:
            print("✗ No data loaded")
            return
        
        print(f"\n📊 Data Summary:")
        print(f"Rows: {len(self.df)}")
        print(f"Columns: {len(self.df.columns)}")
        print(f"\nColumn Names:")
        for col in self.df.columns:
            print(f"  - {col}")

# Example usage
if __name__ == "__main__":
    # Example workflow
    processor = ExcelProcessor("data.xlsx")
    
    if processor.load_data():
        processor.show_summary()
        processor.remove_empty_rows()
        processor.remove_duplicates()
        processor.save_data("cleaned_data.xlsx")
