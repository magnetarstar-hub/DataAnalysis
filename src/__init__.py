"""
Data Analysis Project Package

This package contains modules for:
- Data loading and exploration
- Exploratory data analysis (EDA)
- Missing value handling
- Relationship analysis
- Linear regression
- Principal Component Analysis (PCA)

Author: Your Name
License: MIT
Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"
__license__ = "MIT"

# Import main classes for easier access
from src.data_loader import DataLoader
from src.exploratory_analysis import ExploratoryAnalysis
from src.missing_values import MissingValuesHandler
from src.relationships import RelationshipAnalysis
from src.regression import RegressionAnalysis
from src.pca_analysis import PCAAnalysis

__all__ = [
    'DataLoader',
    'ExploratoryAnalysis',
    'MissingValuesHandler',
    'RelationshipAnalysis',
    'RegressionAnalysis',
    'PCAAnalysis'
]
