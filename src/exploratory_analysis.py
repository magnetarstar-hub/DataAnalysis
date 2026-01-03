import pandas as pd
import numpy as np
from scipy import stats

class ExploratoryAnalysis:
    """
    Perform exploratory data analysis with descriptive statistics.
    """
    
    @staticmethod
    def calculate_statistics(df, column):
        """
        Calculate comprehensive statistics for a column.
        
        Args:
            df (pd.DataFrame): Input dataframe
            column (str): Column name
            
        Returns:
            dict: Statistics dictionary
        """
        data = df[column].dropna()
        
        if data.dtype in ['int64', 'float64']:
            return {
                'column': column,
                'dtype': str(data.dtype),
                'count': len(data),
                'mean': data.mean(),
                'median': data.median(),
                'mode': data.mode().values[0] if len(data.mode()) > 0 else np.nan,
                'std_dev': data.std(),
                'variance': data.var(),
                'q1': data.quantile(0.25),
                'q2': data.quantile(0.50),  # Median
                'q3': data.quantile(0.75),
                'min': data.min(),
                'max': data.max(),
                'range': data.max() - data.min(),
                'iqr': data.quantile(0.75) - data.quantile(0.25),
                'skewness': stats.skew(data),
                'kurtosis': stats.kurtosis(data)
            }
        else:
            # Categorical statistics
            return {
                'column': column,
                'dtype': str(data.dtype),
                'count': len(data),
                'unique': data.nunique(),
                'mode': data.mode().values[0] if len(data.mode()) > 0 else np.nan,
                'top_5_values': data.value_counts().head(5).to_dict()
            }
    
    @staticmethod
    def descriptive_statistics(df):
        """
        Generate descriptive statistics for all columns.
        
        Args:
            df (pd.DataFrame): Input dataframe
            
        Returns:
            pd.DataFrame: Statistics summary
        """
        stats_list = []
        
        for column in df.columns:
            stats_list.append(ExploratoryAnalysis.calculate_statistics(df, column))
        
        return pd.DataFrame(stats_list)
    
    @staticmethod
    def get_numeric_summary(df):
        """
        Get summary statistics for numeric columns only.
        
        Args:
            df (pd.DataFrame): Input dataframe
            
        Returns:
            pd.DataFrame: Numeric summary statistics
        """
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        return df[numeric_cols].describe().T
    
    @staticmethod
    def print_detailed_report(df):
        """
        Print detailed exploratory analysis report.
        
        Args:
            df (pd.DataFrame): Input dataframe
        """
        print("\n" + "="*100)
        print("EXPLORATORY DATA ANALYSIS (EDA) REPORT")
        print("="*100)
        
        print("\n1. DATASET OVERVIEW")
        print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")
        print(f"   Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        
        print("\n2. DATA TYPES")
        print(df.dtypes.to_string())
        
        print("\n3. NUMERIC COLUMNS SUMMARY")
        print(df.describe().to_string())
        
        print("\n4. CATEGORICAL COLUMNS SUMMARY")
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            print(f"\n   {col}:")
            print(f"      Unique values: {df[col].nunique()}")
            print(f"      Top 5 values:\n{df[col].value_counts().head(5)}")
        
        print("\n" + "="*100)