# Data Analysis Project - Quick Reference Guide

## 📊 Project Overview

A complete Python data analysis project implementing:
- **Data Loading** - Multiple format support
- **Exploratory Data Analysis (EDA)** - Statistical summaries
- **Missing Value Handling** - Multiple imputation strategies
- **Relationship Analysis** - Correlation studies
- **Linear Regression** - Predictive modeling
- **PCA** - Dimensionality reduction

---

## 🎯 Analysis Pipeline

```
START
  ↓
[1] LOAD DATA
    └─→ data_loader.py
        • Load CSV/Excel/JSON
        • Display basic info
        • Check data types
  ↓
[2] EXPLORATORY DATA ANALYSIS (EDA)
    └─→ exploratory_analysis.py
        • Calculate mean, median, mode
        • Compute quartiles (Q1, Q2, Q3)
        • Std dev, variance, skewness
        • Generate statistical summaries
  ↓
[3] HANDLE MISSING VALUES
    └─→ missing_values.py
        • Detect missing patterns
        • Impute (mean/median/mode/KNN)
        • Drop if needed
        • Analyze missing percentage
  ↓
[4] ANALYZE RELATIONSHIPS
    └─→ relationships.py
        • Calculate correlation matrix
        • Find strong correlations (>0.7)
        • Generate heatmaps
        • Create pairplots
  ↓
[5] LINEAR REGRESSION
    └─→ regression.py
        • Simple & multiple regression
        • Calculate R², MSE, RMSE, MAE
        • Plot regression lines
        • Analyze residuals
  ↓
[6] PRINCIPAL COMPONENT ANALYSIS
    └─→ pca_analysis.py
        • Perform dimensionality reduction
        • Calculate explained variance
        • Plot scree plot & biplot
        • Interpret loadings
  ↓
[7] GENERATE REPORTS
    └─→ results/
        • figures/ (visualizations)
        • reports/ (statistics CSV)
  ↓
END ✅
```

---

## 📁 Module Reference

### 1️⃣ data_loader.py
```python
from data_loader import DataLoader

loader = DataLoader('data.csv')
df = loader.load_data()
loader.display_summary()
info = loader.get_basic_info()
```

**Methods:**
- `load_data()` - Load CSV/Excel/JSON
- `get_basic_info()` - Return dataset info dict
- `display_head(n)` - Show first n rows
- `display_summary()` - Print detailed summary

---

### 2️⃣ exploratory_analysis.py
```python
from exploratory_analysis import ExploratoryAnalysis

# Get statistics for one column
stats = ExploratoryAnalysis.calculate_statistics(df, 'column_name')

# Get statistics for all columns
stats_df = ExploratoryAnalysis.descriptive_statistics(df)

# Get numeric summary
numeric_summary = ExploratoryAnalysis.get_numeric_summary(df)

# Print report
ExploratoryAnalysis.print_detailed_report(df)
```

**Returns:**
- `mean`, `median`, `mode`, `std_dev`, `variance`
- `q1`, `q2`, `q3`, `min`, `max`, `range`, `iqr`
- `skewness`, `kurtosis` (for numeric columns)

---

### 3️⃣ missing_values.py
```python
from missing_values import MissingValuesHandler

# Analyze missing values
missing_df = MissingValuesHandler.analyze_missing_values(df)

# Imputation strategies
df_clean = MissingValuesHandler.impute_mean(df)        # Mean
df_clean = MissingValuesHandler.impute_median(df)      # Median (robust)
df_clean = MissingValuesHandler.impute_mode(df)        # Mode (categorical)
df_clean = MissingValuesHandler.impute_knn(df, n=5)    # KNN

# Remove rows/columns with high missing %
df_clean = MissingValuesHandler.drop_missing(df, threshold=0.5)

# Time series forward fill
df_clean = MissingValuesHandler.forward_fill(df)

# Print report
MissingValuesHandler.print_missing_report(df)
```

---

### 4️⃣ relationships.py
```python
from relationships import RelationshipAnalysis

# Calculate correlations
corr_matrix = RelationshipAnalysis.correlation_matrix(df, method='pearson')
corr_spearman = RelationshipAnalysis.correlation_matrix(df, method='spearman')

# Find strong correlations
strong = RelationshipAnalysis.find_strong_correlations(df, threshold=0.7)

# Visualizations
RelationshipAnalysis.plot_correlation_heatmap(df, save_path='heatmap.png')
RelationshipAnalysis.plot_pairplot(df, save_path='pairplot.png')

# Print report
RelationshipAnalysis.print_relationship_report(df, threshold=0.7)
```

---

### 5️⃣ regression.py
```python
from regression import RegressionAnalysis

# Simple linear regression
results = RegressionAnalysis.simple_linear_regression(X, y)

# Multiple linear regression
results = RegressionAnalysis.multiple_linear_regression(
    df, 
    target_column='target',
    feature_columns=['feat1', 'feat2', 'feat3']
)

# Access results
r2 = results['r2_score']
rmse = results['rmse']
mae = results['mae']
coefficients = results['coefficients']

# Visualizations
RegressionAnalysis.plot_regression_line(X, y, results, save_path='line.png')
RegressionAnalysis.plot_residuals(y_true, y_pred, save_path='residuals.png')

# Print report
RegressionAnalysis.print_regression_report(results)
```

**Metrics:**
- `r2_score` (0-1, higher is better)
- `mse`, `rmse`, `mae` (lower is better)

---

### 6️⃣ pca_analysis.py
```python
from pca_analysis import PCAAnalysis

# Perform PCA
results = PCAAnalysis.perform_pca(df, n_components=10, scale=True)

# Get component loadings
loadings = PCAAnalysis.get_component_loadings(results, component_idx=0)

# Visualizations
PCAAnalysis.plot_scree_plot(results, save_path='scree.png')
PCAAnalysis.plot_biplot(results, pc1=0, pc2=1, save_path='biplot.png')

# Print report
PCAAnalysis.print_pca_report(results, n_components_summary=5)
```

**Returns:**
- `principal_components` - Transformed data
- `explained_variance_ratio` - % variance per component
- `cumulative_variance_ratio` - Cumulative %
- `components` - Loading matrix

---

## 🔧 Configuration (main.py)

```python
# DATA CONFIGURATION
DATA_PATH = 'data/raw/iris.csv'           # Your data file
OUTPUT_DIR = 'results'                     # Output directory

# ANALYSIS PARAMETERS
CORRELATION_THRESHOLD = 0.7                # For finding strong correlations
MISSING_VALUE_THRESHOLD = 0.5              # Drop columns with >50% missing
TARGET_VARIABLE = 'SepalLengthCm'         # For regression
PCA_COMPONENTS = None                      # None = all, or specify number
```

---

## 📊 Understanding Output Metrics

### Descriptive Statistics
| Metric | Meaning | Good Value |
|--------|---------|------------|
| Mean | Average value | Depends on context |
| Median | Middle value | More robust than mean |
| Mode | Most frequent value | For categorical analysis |
| Q1 | 25th percentile | Shows lower quartile |
| Q3 | 75th percentile | Shows upper quartile |
| Std Dev | Spread of data | Lower = more consistent |
| IQR | Q3 - Q1 | Interquartile range |
| Skewness | Distribution asymmetry | 0 = symmetric |

### Correlation
| Range | Interpretation |
|-------|----------------|
| 0.9 to 1.0 | Very Strong positive |
| 0.7 to 0.9 | Strong positive |
| 0.5 to 0.7 | Moderate positive |
| 0.3 to 0.5 | Weak positive |
| 0 to 0.3 | Very weak |
| -0.3 to 0 | Very weak negative |
| -1.0 to -0.9 | Very Strong negative |

### Regression
| Metric | Range | Interpretation |
|--------|-------|----------------|
| R² | 0-1 | % variance explained (higher = better) |
| RMSE | 0-∞ | Average error in same units as target |
| MAE | 0-∞ | Mean absolute error (robust) |
| MSE | 0-∞ | Mean squared error (penalizes large errors) |

### PCA
| Metric | Interpretation |
|--------|----------------|
| Explained Variance | % of total variance captured by component |
| Cumulative Variance | % with N components combined |
| 95% Rule | Usually need 2-5 components for 95% variance |

---

## 💾 Input/Output Files

### Input
```
data/raw/
├── dataset.csv          ← Place your data here
├── data.xlsx
└── data.json
```

### Output (Auto-Generated)
```
results/
├── figures/
│   ├── correlation_heatmap.png
│   ├── pairplot.png
│   ├── regression_diagnostics.png
│   ├── pca_scree_plot.png
│   └── pca_biplot.png
└── reports/
    └── descriptive_statistics.csv
```

---

## 🐍 Python Equivalents

### Instead of Opening Excel Files:
```python
# Read Excel
df = pd.read_excel('data.xlsx', sheet_name='Sheet1')

# Write Excel
df.to_excel('output.xlsx', index=False)
```

### Instead of Using R:
```python
# Mean, median, mode
df['column'].mean()
df['column'].median()
df['column'].mode()

# Quartiles
df['column'].quantile([0.25, 0.5, 0.75])

# Correlation matrix
df.corr()

# Regression (see RegressionAnalysis class)
```

---

## ⚠️ Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "Module not found" | Run `pip install -r requirements.txt` |
| "Data file not found" | Place file in `data/raw/`, check DATA_PATH |
| "Target variable not found" | Check column name in dataset, update TARGET_VARIABLE |
| "All NaN in column" | Check if column has data, increase MISSING_VALUE_THRESHOLD |
| "Regression R² = 0" | Check if target is numeric, features have variance |
| "PCA needs >1 feature" | Need at least 2 numeric columns for PCA |

---

## 🎓 Statistical Formulas Used

```
Mean = (Σ x) / n
Median = Middle value when sorted
Mode = Most frequent value

Std Dev = √(Σ(x - mean)² / n)
Variance = Std Dev²

Quartile 1 = 25th percentile
Quartile 2 = Median
Quartile 3 = 75th percentile

Correlation = Cov(X,Y) / (σx × σy)

R² = 1 - (SS_res / SS_tot)
MSE = Σ(y - ŷ)² / n
RMSE = √MSE
MAE = Σ|y - ŷ| / n

PCA: Find eigenvectors of covariance matrix
```

---

## 🔗 Useful Commands

```bash
# Create virtual environment
python -m venv venv

# Activate
source venv/bin/activate           # macOS/Linux
venv\Scripts\activate              # Windows

# Install packages
pip install -r requirements.txt

# Run analysis
python main.py

# Start Jupyter
jupyter notebook

# Check installed packages
pip list

# Freeze requirements
pip freeze > requirements.txt

# Git commands
git add .
git commit -m "message"
git push origin main
```

---

## 📚 Learning Resources

- **Pandas**: https://pandas.pydata.org/docs/
- **Scikit-learn**: https://scikit-learn.org/
- **Matplotlib**: https://matplotlib.org/
- **Statistics**: https://en.wikipedia.org/wiki/List_of_statistical_tests
- **Regression**: https://scikit-learn.org/stable/modules/linear_model.html
- **PCA**: https://scikit-learn.org/stable/modules/decomposition.html#pca

---

## ✅ Checklist Before Running Analysis

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] `requirements.txt` installed
- [ ] Data file placed in `data/raw/`
- [ ] `DATA_PATH` configured correctly
- [ ] `TARGET_VARIABLE` set correctly
- [ ] Output directories exist (auto-created by main.py)
- [ ] Ready to run: `python main.py`

---

**Last Updated**: January 2026
**Project Version**: 1.0.0
**Python**: 3.8+