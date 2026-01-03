import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

class RegressionAnalysis:
    """
    Perform linear regression analysis.
    """
    
    @staticmethod
    def simple_linear_regression(X, y):
        """
        Perform simple linear regression.
        
        Args:
            X (pd.Series or np.array): Independent variable
            y (pd.Series or np.array): Dependent variable
            
        Returns:
            dict: Regression results
        """
        if isinstance(X, pd.Series):
            X = X.values.reshape(-1, 1)
        elif isinstance(X, np.ndarray) and X.ndim == 1:
            X = X.reshape(-1, 1)
        
        model = LinearRegression()
        model.fit(X, y)
        
        y_pred = model.predict(X)
        
        return {
            'model': model,
            'coefficients': {
                'intercept': model.intercept_,
                'slope': model.coef_[0]
            },
            'predictions': y_pred,
            'r2_score': r2_score(y, y_pred),
            'mse': mean_squared_error(y, y_pred),
            'rmse': np.sqrt(mean_squared_error(y, y_pred)),
            'mae': mean_absolute_error(y, y_pred)
        }
    
    @staticmethod
    def multiple_linear_regression(df, target_column, feature_columns=None):
        """
        Perform multiple linear regression.
        
        Args:
            df (pd.DataFrame): Input dataframe
            target_column (str): Name of target variable
            feature_columns (list): Names of feature columns. If None, uses all numeric except target.
            
        Returns:
            dict: Regression results
        """
        # Prepare data
        if feature_columns is None:
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            feature_columns = [col for col in numeric_cols if col != target_column]
        
        X = df[feature_columns].dropna()
        y = df.loc[X.index, target_column]
        
        # Fit model
        model = LinearRegression()
        model.fit(X, y)
        
        y_pred = model.predict(X)
        
        # Calculate metrics
        results = {
            'model': model,
            'features': feature_columns,
            'target': target_column,
            'coefficients': dict(zip(feature_columns, model.coef_)),
            'intercept': model.intercept_,
            'predictions': y_pred,
            'r2_score': r2_score(y, y_pred),
            'mse': mean_squared_error(y, y_pred),
            'rmse': np.sqrt(mean_squared_error(y, y_pred)),
            'mae': mean_absolute_error(y, y_pred),
            'residuals': y.values - y_pred
        }
        
        return results
    
    @staticmethod
    def plot_regression_line(X, y, results, figsize=(10, 6), save_path=None):
        """
        Plot regression line with data points.
        
        Args:
            X (pd.Series or np.array): Independent variable
            y (pd.Series or np.array): Dependent variable
            results (dict): Results from simple_linear_regression
            figsize (tuple): Figure size
            save_path (str): Path to save figure
        """
        if isinstance(X, pd.Series):
            X_values = X.values
        else:
            X_values = X
        
        plt.figure(figsize=figsize)
        plt.scatter(X_values, y, alpha=0.6, label='Data points')
        plt.plot(X_values, results['predictions'], color='red', linewidth=2, label='Regression line')
        plt.xlabel('Independent Variable')
        plt.ylabel('Dependent Variable')
        plt.title(f'Linear Regression (R² = {results["r2_score"]:.4f})')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Regression plot saved to {save_path}")
        
        plt.show()
    
    @staticmethod
    def plot_residuals(y_true, y_pred, figsize=(12, 5), save_path=None):
        """
        Plot residual diagnostics.
        
        Args:
            y_true (np.array): Actual values
            y_pred (np.array): Predicted values
            figsize (tuple): Figure size
            save_path (str): Path to save figure
        """
        residuals = y_true - y_pred
        
        fig, axes = plt.subplots(1, 2, figsize=figsize)
        
        # Residuals vs Fitted
        axes[0].scatter(y_pred, residuals, alpha=0.6)
        axes[0].axhline(y=0, color='red', linestyle='--', linewidth=2)
        axes[0].set_xlabel('Fitted Values')
        axes[0].set_ylabel('Residuals')
        axes[0].set_title('Residuals vs Fitted Values')
        axes[0].grid(True, alpha=0.3)
        
        # Q-Q plot approximation (histogram)
        axes[1].hist(residuals, bins=30, edgecolor='black', alpha=0.7)
        axes[1].set_xlabel('Residuals')
        axes[1].set_ylabel('Frequency')
        axes[1].set_title('Distribution of Residuals')
        axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Residual plot saved to {save_path}")
        
        plt.show()
    
    @staticmethod
    def print_regression_report(results):
        """
        Print detailed regression analysis report.
        
        Args:
            results (dict): Results from linear regression
        """
        print("\n" + "="*100)
        print("LINEAR REGRESSION ANALYSIS REPORT")
        print("="*100)
        
        print("\n1. MODEL COEFFICIENTS")
        if isinstance(results['coefficients'], dict) and len(results['coefficients']) > 1:
            # Multiple regression
            print(f"\n   Intercept: {results['intercept']:.6f}")
            for feature, coef in results['coefficients'].items():
                print(f"   {feature}: {coef:.6f}")
        else:
            # Simple regression
            if isinstance(results['coefficients'], dict):
                print(f"\n   Intercept: {results['coefficients'].get('intercept', 0):.6f}")
                print(f"   Slope: {results['coefficients'].get('slope', 0):.6f}")
            else:
                print(f"\n   Intercept: {results['intercept']:.6f}")
        
        print("\n2. MODEL PERFORMANCE METRICS")
        print(f"\n   R² Score: {results['r2_score']:.6f}")
        print(f"   Mean Squared Error (MSE): {results['mse']:.6f}")
        print(f"   Root Mean Squared Error (RMSE): {results['rmse']:.6f}")
        print(f"   Mean Absolute Error (MAE): {results['mae']:.6f}")
        
        print("\n3. INTERPRETATION")
        print(f"\n   The model explains {results['r2_score']*100:.2f}% of the variance in the target variable.")
        print(f"   Average prediction error: {results['mae']:.6f} units")
        
        print("\n" + "="*100)