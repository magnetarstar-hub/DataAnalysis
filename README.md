# Data Analysis Project: Statistical Exploration & Regression Analysis

A comprehensive Python project for exploratory data analysis, handling missing values, analyzing variable relationships, and performing linear regression with Principal Component Analysis (PCA).

## 📋 Project Overview

This project implements a complete data science pipeline following best practices:

- **Data Selection**: Load and explore real datasets
- **Exploratory Data Analysis (EDA)**: Describe data using statistics (mean, median, mode, quartiles)
- **Missing Value Handling**: Identify and handle missing data appropriately
- **Relationship Analysis**: Explore correlations and relationships between variables
- **Advanced Analysis**: Linear regression and PCA for dimensionality reduction

## 🎯 Key Features

- ✅ Real dataset handling (customizable)
- ✅ Comprehensive statistical summaries (mean, median, mode, Q1, Q2, Q3)
- ✅ Missing value detection and imputation strategies
- ✅ Correlation analysis and visualization
- ✅ Linear regression with interpretation
- ✅ Principal Component Analysis (PCA)
- ✅ Publication-ready visualizations
- ✅ Detailed reporting and insights

## 📦 Installation

### Prerequisites
- Python 3.8+
- pip or conda package manager

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/data-analysis-project.git
   cd data-analysis-project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 📂 Project Structure

```
data-analysis-project/
├── README.md                    # Project documentation
├── requirements.txt             # Python dependencies
├── data/
│   ├── raw/                    # Original datasets
│   └── processed/              # Cleaned datasets
├── src/
│   ├── __init__.py
│   ├── data_loader.py          # Data loading utilities
│   ├── exploratory_analysis.py # EDA functions
│   ├── missing_values.py       # Missing value handling
│   ├── relationships.py        # Correlation analysis
│   ├── regression.py           # Linear regression
│   └── pca_analysis.py         # PCA implementation
├── notebooks/
│   └── analysis.ipynb          # Jupyter notebook for exploration
├── results/
│   ├── figures/                # Generated plots
│   └── reports/                # Analysis reports
└── main.py                     # Main analysis script
```

## 🚀 Quick Start

### Run the Complete Analysis

```bash
python main.py
```

### Step-by-Step Usage

```python
from src.data_loader import load_data
from src.exploratory_analysis import descriptive_statistics
from src.missing_values import handle_missing_values
from src.relationships import analyze_relationships
from src.regression import linear_regression_analysis
from src.pca_analysis import perform_pca

# 1. Load data
df = load_data('data/raw/your_dataset.csv')

# 2. Descriptive statistics
stats = descriptive_statistics(df)
print(stats)

# 3. Handle missing values
df_clean = handle_missing_values(df)

# 4. Analyze relationships
correlation_matrix = analyze_relationships(df_clean)

# 5. Linear regression
results = linear_regression_analysis(df_clean, 'target_column')

# 6. PCA analysis
pca_results = perform_pca(df_clean)
```

## 📊 Analysis Components

### 1. Data Selection & Description
- Load datasets from CSV, Excel, or databases
- Display basic information (shape, data types, memory usage)
- Generate summary statistics

### 2. Exploratory Data Analysis
**Metrics Calculated:**
- **Mean**: Average value of each variable
- **Median (Q2)**: Middle value (50th percentile)
- **Mode**: Most frequently occurring value
- **Quartiles**: Q1 (25th), Q2 (50th), Q3 (75th) percentiles
- **Standard Deviation**: Measure of variability
- **Range & IQR**: Spread of data

### 3. Missing Values Analysis
- Detection and quantification of missing values
- Imputation strategies:
  - Mean imputation for numerical columns
  - Mode imputation for categorical columns
  - Forward/backward fill for time series
  - Removal of rows/columns with high missing percentage

### 4. Relationships Analysis
- **Pearson Correlation**: Linear relationships between continuous variables
- **Spearman Correlation**: Rank-based relationships
- **Heatmaps**: Visualization of correlation matrices
- **Scatter Plots**: Pairwise variable relationships

### 5. Linear Regression
- Simple and multiple linear regression
- Model evaluation metrics:
  - R² Score
  - Mean Squared Error (MSE)
  - Root Mean Squared Error (RMSE)
  - Mean Absolute Error (MAE)
- Coefficient interpretation
- Residual analysis

### 6. Principal Component Analysis (PCA)
- Dimensionality reduction
- Explained variance analysis
- Scree plots
- PC loading interpretation
- Visualization of data in PC space

## 📈 Output Files

Generated automatically in `results/`:

### Figures
- `correlation_heatmap.png` - Variable correlations
- `missing_values_plot.png` - Missing data visualization
- `regression_diagnostics.png` - Model diagnostics
- `pca_variance_explained.png` - PCA scree plot
- `pca_biplot.png` - PCA loadings visualization

### Reports
- `analysis_report.txt` - Comprehensive text report
- `statistics_summary.csv` - Exported statistics table

## 🛠️ Dependencies

```
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=0.24.0
matplotlib>=3.4.0
seaborn>=0.11.0
scipy>=1.7.0
jupyter>=1.0.0
```

See `requirements.txt` for complete list.

## 💡 Usage Examples

### Load Your Dataset
```python
# CSV file
df = load_data('data/raw/iris.csv')

# Excel file
df = load_data('data/raw/data.xlsx')
```

### Customize Analysis
Edit `main.py` to:
- Change dataset path
- Specify target variable for regression
- Adjust PCA components
- Modify imputation strategy

## 🔍 Example Analysis

For the Iris dataset:

```
Mean Sepal Length: 5.84 cm
Median Sepal Length: 5.80 cm
Missing Values: 0
Correlation (Sepal vs Petal): 0.87
R² Score (Linear Regression): 0.92
PCA Variance Explained (2 components): 95.7%
```

## 📝 Interpreting Results

### Descriptive Statistics
- **Mean vs Median**: Difference indicates skewness
- **High Std Dev**: Greater variability in data

### Correlations
- **r > 0.7**: Strong positive relationship
- **r < -0.7**: Strong negative relationship
- **|r| < 0.3**: Weak relationship

### Regression
- **High R²**: Model explains most variance
- **Low RMSE**: Predictions are accurate
- **Significant coefficients**: Variables contribute to prediction

### PCA
- **High explained variance (≥95%)**: Few PCs needed
- **Loadings**: Show which original variables influence each PC

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👤 Author

Your Name - [GitHub](https://github.com/yourusername)

## 📞 Support

For questions or issues:
- Open an [Issue](https://github.com/yourusername/data-analysis-project/issues)
- Email: your.email@example.com

## 🔗 Resources

- [Pandas Documentation](https://pandas.pydata.org/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Matplotlib Gallery](https://matplotlib.org/gallery/)
- [Linear Regression Guide](https://en.wikipedia.org/wiki/Linear_regression)
- [PCA Tutorial](https://scikit-learn.org/stable/modules/decomposition.html#pca)

## 📚 References

1. Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning. Springer.
2. Scikit-learn: Machine Learning in Python. Pedregosa et al., 2011.
3. McKinney, W. (2012). Python for Data Analysis. O'Reilly Media.

---

**Last Updated**: January 2026
**Python Version**: 3.8+
**Status**: Active Development