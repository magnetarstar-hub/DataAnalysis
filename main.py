"""
Main Analysis Script
Data Analysis Project: Statistical Exploration & Regression Analysis

This script orchestrates the complete data analysis pipeline:
1. Data loading and exploration
2. Missing value handling
3. Relationship analysis
4. Linear regression
5. Principal Component Analysis

Usage:
    python main.py

Modify the configuration section to use your own dataset.
"""

import os
import sys
import pandas as pd
import numpy as np
from pathlib import Path

# Import analysis modules
from src.data_loader import DataLoader
from src.exploratory_analysis import ExploratoryAnalysis
from src.missing_values import MissingValuesHandler
from src.relationships import RelationshipAnalysis
from src.regression import RegressionAnalysis
from src.pca_analysis import PCAAnalysis

# ==================== CONFIGURATION ====================

# Data configuration
DATA_PATH = 'data/train.csv'  # Change this to your dataset path
OUTPUT_DIR = 'SalePrice'

# Analysis parameters
CORRELATION_THRESHOLD = 0.7
MISSING_VALUE_THRESHOLD = 0.5
TARGET_VARIABLE = 'SepalLengthCm'  # Change to your target variable
PCA_COMPONENTS = None  # None = all components, or specify a number

# ==================== MAIN ANALYSIS FUNCTION ====================

def main():
    """
    Execute the complete data analysis pipeline.
    """

    print("\n" + "="*100)
    print("DATA ANALYSIS PROJECT: STATISTICAL EXPLORATION & REGRESSION ANALYSIS")
    print("="*100)

    # Create output directory if it doesn't exist
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    Path(f'{OUTPUT_DIR}/figures').mkdir(parents=True, exist_ok=True)
    Path(f'{OUTPUT_DIR}/reports').mkdir(parents=True, exist_ok=True)

    # ==================== STEP 1: LOAD DATA ====================

    print("\n[STEP 1] Loading data...")

    if not os.path.exists(DATA_PATH):
        print(f"❌ Error: Data file not found at {DATA_PATH}")
        print("Please ensure your dataset is in the correct location.")
        return

    loader = DataLoader(DATA_PATH)
    df = loader.load_data()

    print(f"✓ Data loaded successfully!")
    loader.display_summary()

    # ==================== STEP 2: EXPLORATORY DATA ANALYSIS ====================

    print("\n[STEP 2] Performing exploratory data analysis...")

    ExploratoryAnalysis.print_detailed_report(df)

    # Export statistics to CSV
    stats_df = ExploratoryAnalysis.descriptive_statistics(df)
    stats_df.to_csv(f'{OUTPUT_DIR}/reports/descriptive_statistics.csv', index=False)
    print(f"✓ Statistics exported to {OUTPUT_DIR}/reports/descriptive_statistics.csv")

    # ==================== STEP 3: MISSING VALUES ANALYSIS ====================

    print("\n[STEP 3] Analyzing and handling missing values...")

    MissingValuesHandler.print_missing_report(df)

    # Handle missing values (using median imputation for this example)
    df_clean = MissingValuesHandler.impute_median(df)
    print(f"\n✓ Missing values handled using median imputation")

    # Verify no missing values remain
    print(f"✓ Remaining missing values: {df_clean.isnull().sum().sum()}")

    # ==================== STEP 4: RELATIONSHIP ANALYSIS ====================

    print("\n[STEP 4] Analyzing relationships between variables...")

    RelationshipAnalysis.print_relationship_report(df_clean, threshold=CORRELATION_THRESHOLD)

    # Create visualizations
    print("\nGenerating correlation heatmap...")
    RelationshipAnalysis.plot_correlation_heatmap(
        df_clean,
        save_path=f'{OUTPUT_DIR}/figures/correlation_heatmap.png'
    )

    # Create pairplot for numeric columns
    numeric_cols = df_clean.select_dtypes(include=[np.number]).columns.tolist()
    if len(numeric_cols) <= 6:  # Only if manageable
        print("\nGenerating pairplot...")
        RelationshipAnalysis.plot_pairplot(
            df_clean,
            columns=numeric_cols,
            save_path=f'{OUTPUT_DIR}/figures/pairplot.png'
        )

    # ==================== STEP 5: LINEAR REGRESSION ====================

    print("\n[STEP 5] Performing linear regression analysis...")

    if TARGET_VARIABLE not in df_clean.columns:
        print(f"⚠ Warning: Target variable '{TARGET_VARIABLE}' not found in dataset")
        print(f"Available columns: {list(df_clean.columns)}")
    else:
        try:
            # Perform multiple linear regression
            reg_results = RegressionAnalysis.multiple_linear_regression(
                df_clean,
                target_column=TARGET_VARIABLE
            )

            RegressionAnalysis.print_regression_report(reg_results)

            # Create residual plot
            print("\nGenerating residual diagnostics plot...")
            RegressionAnalysis.plot_residuals(
                reg_results['predictions'] + reg_results['residuals'],
                reg_results['predictions'],
                save_path=f'{OUTPUT_DIR}/figures/regression_diagnostics.png'
            )

        except Exception as e:
            print(f"⚠ Warning: Regression analysis failed - {str(e)}")

    # ==================== STEP 6: PRINCIPAL COMPONENT ANALYSIS ====================

    print("\n[STEP 6] Performing Principal Component Analysis (PCA)...")

    try:
        pca_results = PCAAnalysis.perform_pca(df_clean, n_components=PCA_COMPONENTS)

        PCAAnalysis.print_pca_report(pca_results)

        # Create scree plot
        print("\nGenerating PCA scree plot...")
        PCAAnalysis.plot_scree_plot(
            pca_results,
            save_path=f'{OUTPUT_DIR}/figures/pca_scree_plot.png'
        )

        # Create biplot if we have enough components
        if len(pca_results['explained_variance_ratio']) >= 2:
            print("Generating PCA biplot...")
            PCAAnalysis.plot_biplot(
                pca_results,
                pc1=0,
                pc2=1,
                save_path=f'{OUTPUT_DIR}/figures/pca_biplot.png'
            )

    except Exception as e:
        print(f"⚠ Warning: PCA analysis failed - {str(e)}")

    # ==================== SUMMARY ====================

    print("\n" + "="*100)
    print("ANALYSIS COMPLETE!")
    print("="*100)
    print(f"\n✓ Results saved to: {OUTPUT_DIR}/")
    print(f"  ├── figures/         (Visualizations)")
    print(f"  └── reports/         (Statistical summaries)")
    print("\n" + "="*100 + "\n")


if __name__ == "__main__":
    main()
