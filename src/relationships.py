import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr, spearmanr

class RelationshipAnalysis:
    """
    Analyze relationships between variables.
    """
    
    @staticmethod
    def correlation_matrix(df, method='pearson'):
        """
        Calculate correlation matrix.
        
        Args:
            df (pd.DataFrame): Input dataframe with numeric columns
            method (str): 'pearson' or 'spearman'
            
        Returns:
            pd.DataFrame: Correlation matrix
        """
        numeric_df = df.select_dtypes(include=[np.number])
        return numeric_df.corr(method=method)
    
    @staticmethod
    def find_strong_correlations(df, threshold=0.7, method='pearson'):
        """
        Find variable pairs with strong correlations.
        
        Args:
            df (pd.DataFrame): Input dataframe
            threshold (float): Correlation threshold (0-1)
            method (str): 'pearson' or 'spearman'
            
        Returns:
            list: List of (var1, var2, correlation) tuples
        """
        corr_matrix = RelationshipAnalysis.correlation_matrix(df, method=method)
        
        strong_pairs = []
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                corr_value = corr_matrix.iloc[i, j]
                if abs(corr_value) >= threshold:
                    strong_pairs.append({
                        'Variable_1': corr_matrix.columns[i],
                        'Variable_2': corr_matrix.columns[j],
                        'Correlation': corr_value,
                        'Strength': RelationshipAnalysis._classify_correlation(corr_value)
                    })
        
        return sorted(strong_pairs, key=lambda x: abs(x['Correlation']), reverse=True)
    
    @staticmethod
    def _classify_correlation(corr_value):
        """
        Classify correlation strength.
        
        Args:
            corr_value (float): Correlation coefficient
            
        Returns:
            str: Strength classification
        """
        abs_corr = abs(corr_value)
        
        if abs_corr >= 0.9:
            return 'Very Strong'
        elif abs_corr >= 0.7:
            return 'Strong'
        elif abs_corr >= 0.5:
            return 'Moderate'
        elif abs_corr >= 0.3:
            return 'Weak'
        else:
            return 'Very Weak'

    @staticmethod
    def plot_correlation_heatmap(df, figsize=(18, 14), save_path=None):
        numeric_df = df.select_dtypes(include=[np.number])
        corr_matrix = numeric_df.corr()

        plt.figure(figsize=figsize)
        ax = sns.heatmap(
            corr_matrix,
            annot=False,  # IMPORTANT: no numbers in cells
            cmap='coolwarm', center=0,
            square=True, linewidths=0.5,
            cbar_kws={"shrink": 0.8},
            vmin=-1, vmax=1
        )

        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right", fontsize=8)
        ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=8)
        plt.title('Correlation Matrix Heatmap', fontsize=16, fontweight='bold')
        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()

    @staticmethod
    def plot_pairplot(df, columns=None, figsize=(12, 10), save_path=None):
        """
        Create pairplot for variable relationships.
        
        Args:
            df (pd.DataFrame): Input dataframe
            columns (list): Specific columns to plot
            figsize (tuple): Figure size
            save_path (str): Path to save figure
        """
        if columns:
            df_subset = df[columns]
        else:
            df_subset = df.select_dtypes(include=[np.number])
        
        pairplot = sns.pairplot(df_subset, diag_kind='hist')
        pairplot.fig.suptitle('Pairplot of Variables', fontsize=16, fontweight='bold', y=0.995)
        
        if save_path:
            pairplot.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Pairplot saved to {save_path}")
        
        plt.show()
    
    @staticmethod
    def print_relationship_report(df, threshold=0.7):
        """
        Print detailed relationship analysis report.
        
        Args:
            df (pd.DataFrame): Input dataframe
            threshold (float): Correlation threshold
        """
        print("\n" + "="*100)
        print("RELATIONSHIP ANALYSIS REPORT")
        print("="*100)
        
        print("\n1. CORRELATION MATRIX (Pearson)")
        corr_matrix = RelationshipAnalysis.correlation_matrix(df, method='pearson')
        print(corr_matrix.to_string())
        
        print("\n\n2. STRONG CORRELATIONS (threshold >= 0.7)")
        strong_corr = RelationshipAnalysis.find_strong_correlations(df, threshold=threshold)
        
        if not strong_corr:
            print("   No strong correlations found.")
        else:
            for pair in strong_corr:
                print(f"\n   {pair['Variable_1']} <-> {pair['Variable_2']}")
                print(f"      Correlation: {pair['Correlation']:.4f}")
                print(f"      Strength: {pair['Strength']}")
        
        print("\n" + "="*100)