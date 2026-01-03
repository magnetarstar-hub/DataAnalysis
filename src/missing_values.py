import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer, KNNImputer

class MissingValuesHandler:
    """
    Handle missing values in datasets.
    """
    
    @staticmethod
    def analyze_missing_values(df):
        """
        Analyze missing values in the dataset.
        
        Args:
            df (pd.DataFrame): Input dataframe
            
        Returns:
            pd.DataFrame: Missing values summary
        """
        missing_data = pd.DataFrame({
            'Column': df.columns,
            'Missing_Count': df.isnull().sum(),
            'Missing_Percentage': (df.isnull().sum() / len(df)) * 100,
            'Data_Type': df.dtypes
        })
        
        return missing_data[missing_data['Missing_Count'] > 0].sort_values(
            'Missing_Percentage', ascending=False
        )
    
    @staticmethod
    def impute_mean(df, columns=None):
        """
        Impute missing values with mean (for numeric columns).
        
        Args:
            df (pd.DataFrame): Input dataframe
            columns (list): Specific columns to impute. If None, all numeric columns.
            
        Returns:
            pd.DataFrame: Dataframe with imputed values
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=[np.number]).columns
        
        imputer = SimpleImputer(strategy='mean')
        df_copy[columns] = imputer.fit_transform(df_copy[columns])
        
        return df_copy
    
    @staticmethod
    def impute_median(df, columns=None):
        """
        Impute missing values with median (robust to outliers).
        
        Args:
            df (pd.DataFrame): Input dataframe
            columns (list): Specific columns to impute. If None, all numeric columns.
            
        Returns:
            pd.DataFrame: Dataframe with imputed values
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=[np.number]).columns
        
        imputer = SimpleImputer(strategy='median')
        df_copy[columns] = imputer.fit_transform(df_copy[columns])
        
        return df_copy
    
    @staticmethod
    def impute_mode(df, columns=None):
        """
        Impute missing values with mode (for categorical columns).
        
        Args:
            df (pd.DataFrame): Input dataframe
            columns (list): Specific columns to impute. If None, all non-numeric columns.
            
        Returns:
            pd.DataFrame: Dataframe with imputed values
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(exclude=[np.number]).columns
        
        imputer = SimpleImputer(strategy='most_frequent')
        df_copy[columns] = imputer.fit_transform(df_copy[columns])
        
        return df_copy
    
    @staticmethod
    def impute_knn(df, n_neighbors=5, columns=None):
        """
        Impute missing values using KNN approach.
        
        Args:
            df (pd.DataFrame): Input dataframe
            n_neighbors (int): Number of neighbors to consider
            columns (list): Specific columns to impute. If None, all numeric columns.
            
        Returns:
            pd.DataFrame: Dataframe with imputed values
        """
        df_copy = df.copy()
        
        # Only numeric columns for KNN
        numeric_cols = df_copy.select_dtypes(include=[np.number]).columns.tolist()
        
        if columns is None:
            columns = numeric_cols
        
        imputer = KNNImputer(n_neighbors=n_neighbors)
        df_copy[numeric_cols] = imputer.fit_transform(df_copy[numeric_cols])
        
        return df_copy
    
    @staticmethod
    def drop_missing(df, threshold=0.5):
        """
        Drop rows or columns with high missing value percentage.
        
        Args:
            df (pd.DataFrame): Input dataframe
            threshold (float): Missing percentage threshold (0-1)
            
        Returns:
            pd.DataFrame: Cleaned dataframe
        """
        df_copy = df.copy()
        
        # Drop columns with high missing percentage
        columns_to_drop = []
        for col in df_copy.columns:
            missing_pct = df_copy[col].isnull().sum() / len(df_copy)
            if missing_pct > threshold:
                columns_to_drop.append(col)
        
        df_copy = df_copy.drop(columns=columns_to_drop)
        
        # Drop rows with any remaining missing values
        df_copy = df_copy.dropna()
        
        return df_copy
    
    @staticmethod
    def forward_fill(df, columns=None):
        """
        Forward fill missing values (useful for time series).
        
        Args:
            df (pd.DataFrame): Input dataframe
            columns (list): Specific columns to fill. If None, all columns.
            
        Returns:
            pd.DataFrame: Dataframe with forward filled values
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.columns
        
        return df_copy[columns].fillna(method='ffill')
    
    @staticmethod
    def print_missing_report(df):
        """
        Print detailed missing values report.
        
        Args:
            df (pd.DataFrame): Input dataframe
        """
        print("\n" + "="*80)
        print("MISSING VALUES ANALYSIS REPORT")
        print("="*80)
        
        missing_analysis = MissingValuesHandler.analyze_missing_values(df)
        
        if missing_analysis.empty:
            print("\n✓ No missing values found in the dataset!")
        else:
            print("\nMissing Values Summary:")
            print(missing_analysis.to_string(index=False))
        
        print("\n" + "="*80)