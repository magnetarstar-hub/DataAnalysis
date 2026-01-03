import pandas as pd
import numpy as np
from pathlib import Path

class DataLoader:
    """
    Utility class for loading and initial exploration of datasets.
    """
    
    def __init__(self, filepath):
        """
        Initialize DataLoader with file path.
        
        Args:
            filepath (str): Path to data file (CSV, Excel, etc.)
        """
        self.filepath = filepath
        self.df = None
    
    def load_data(self):
        """
        Load data from file based on extension.
        
        Returns:
            pd.DataFrame: Loaded dataset
        """
        filepath = Path(self.filepath)
        
        if filepath.suffix == '.csv':
            self.df = pd.read_csv(filepath)
        elif filepath.suffix in ['.xlsx', '.xls']:
            self.df = pd.read_excel(filepath)
        elif filepath.suffix == '.json':
            self.df = pd.read_json(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath.suffix}")
        
        return self.df
    
    def get_basic_info(self):
        """
        Get basic information about the dataset.
        
        Returns:
            dict: Dataset information
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        return {
            'shape': self.df.shape,
            'columns': list(self.df.columns),
            'dtypes': self.df.dtypes.to_dict(),
            'memory_usage': self.df.memory_usage(deep=True).sum() / 1024**2,  # MB
            'index_info': str(self.df.index)
        }
    
    def display_head(self, n=5):
        """
        Display first n rows of the dataset.
        
        Args:
            n (int): Number of rows to display
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        return self.df.head(n)
    
    def display_summary(self):
        """
        Display comprehensive dataset summary.
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        print("\n" + "="*80)
        print("DATASET SUMMARY")
        print("="*80)
        print(f"\nShape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        print(f"\nData Types:\n{self.df.dtypes}")
        print(f"\nMissing Values:\n{self.df.isnull().sum()}")
        print(f"\nMemory Usage: {self.df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        print("\n" + "="*80)