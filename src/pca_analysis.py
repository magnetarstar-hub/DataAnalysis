import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

class PCAAnalysis:
    """
    Perform Principal Component Analysis (PCA).
    """
    
    @staticmethod
    def perform_pca(df, n_components=None, scale=True):
        """
        Perform PCA on numeric features.
        
        Args:
            df (pd.DataFrame): Input dataframe
            n_components (int): Number of components. If None, uses min(n_features, n_samples).
            scale (bool): Whether to scale the data
            
        Returns:
            dict: PCA results
        """
        # Select numeric columns
        numeric_df = df.select_dtypes(include=[np.number])
        
        # Scale data if requested
        if scale:
            scaler = StandardScaler()
            data_scaled = scaler.fit_transform(numeric_df)
        else:
            data_scaled = numeric_df.values
            scaler = None
        
        # Perform PCA
        if n_components is None:
            n_components = min(numeric_df.shape)
        
        pca = PCA(n_components=n_components)
        principal_components = pca.fit_transform(data_scaled)
        
        return {
            'pca': pca,
            'principal_components': principal_components,
            'explained_variance_ratio': pca.explained_variance_ratio_,
            'cumulative_variance_ratio': np.cumsum(pca.explained_variance_ratio_),
            'components': pca.components_,
            'feature_names': numeric_df.columns.tolist(),
            'scaler': scaler,
            'original_data': numeric_df
        }
    
    @staticmethod
    def get_component_loadings(results, component_idx=0):
        """
        Get loadings (coefficients) for a principal component.
        
        Args:
            results (dict): Results from perform_pca
            component_idx (int): Component index
            
        Returns:
            pd.DataFrame: Component loadings
        """
        loadings = results['components'][component_idx]
        
        loadings_df = pd.DataFrame({
            'Feature': results['feature_names'],
            'Loading': loadings,
            'Abs_Loading': np.abs(loadings)
        })
        
        return loadings_df.sort_values('Abs_Loading', ascending=False)
    
    @staticmethod
    def plot_scree_plot(results, figsize=(10, 6), save_path=None):
        """
        Plot scree plot showing explained variance.
        
        Args:
            results (dict): Results from perform_pca
            figsize (tuple): Figure size
            save_path (str): Path to save figure
        """
        n_components = len(results['explained_variance_ratio'])
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
        
        # Scree plot
        ax1.bar(range(1, n_components + 1), results['explained_variance_ratio'], 
                alpha=0.7, edgecolor='black')
        ax1.plot(range(1, n_components + 1), results['explained_variance_ratio'], 
                 'ro-', linewidth=2)
        ax1.set_xlabel('Principal Component')
        ax1.set_ylabel('Explained Variance Ratio')
        ax1.set_title('Scree Plot')
        ax1.grid(True, alpha=0.3)
        ax1.set_xticks(range(1, min(n_components + 1, 11)))
        
        # Cumulative variance
        ax2.plot(range(1, n_components + 1), results['cumulative_variance_ratio'], 
                 'bo-', linewidth=2)
        ax2.axhline(y=0.95, color='r', linestyle='--', label='95% threshold')
        ax2.set_xlabel('Number of Components')
        ax2.set_ylabel('Cumulative Explained Variance Ratio')
        ax2.set_title('Cumulative Explained Variance')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        ax2.set_xticks(range(1, min(n_components + 1, 11)))
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Scree plot saved to {save_path}")
        
        plt.show()
    
    @staticmethod
    def plot_biplot(results, pc1=0, pc2=1, figsize=(10, 8), save_path=None):
        """
        Create a biplot for two principal components.
        
        Args:
            results (dict): Results from perform_pca
            pc1 (int): First principal component index
            pc2 (int): Second principal component index
            figsize (tuple): Figure size
            save_path (str): Path to save figure
        """
        # Plot scores
        plt.figure(figsize=figsize)
        
        scores = results['principal_components']
        plt.scatter(scores[:, pc1], scores[:, pc2], alpha=0.6, s=50)
        
        # Plot loadings as arrows
        loadings = results['components']
        scores_max = np.abs(scores[:, [pc1, pc2]]).max()
        loadings_max = np.abs(loadings[[pc1, pc2], :]).max()
        scale_factor = scores_max / loadings_max
        for i, feature in enumerate(results['feature_names']):
            plt.arrow(0, 0, loadings[pc1, i]*scale_factor, loadings[pc2, i]*scale_factor,
                     head_width=0.1, head_length=0.1, fc='red', ec='red', alpha=0.7)
            plt.text(loadings[pc1, i]*scale_factor*1.15, loadings[pc2, i]*scale_factor*1.15,
                    feature, fontsize=10, ha='center', va='center')
        
        plt.xlabel(f'PC{pc1+1} ({results["explained_variance_ratio"][pc1]*100:.2f}%)')
        plt.ylabel(f'PC{pc2+1} ({results["explained_variance_ratio"][pc2]*100:.2f}%)')
        plt.title('PCA Biplot')
        plt.grid(True, alpha=0.3)
        plt.axhline(y=0, color='k', linestyle='--', linewidth=0.5)
        plt.axvline(x=0, color='k', linestyle='--', linewidth=0.5)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Biplot saved to {save_path}")
        
        plt.show()
    
    @staticmethod
    def print_pca_report(results, n_components_summary=5):
        """
        Print detailed PCA report.
        
        Args:
            results (dict): Results from perform_pca
            n_components_summary (int): Number of components to summarize
        """
        print("\n" + "="*100)
        print("PRINCIPAL COMPONENT ANALYSIS (PCA) REPORT")
        print("="*100)
        
        print("\n1. EXPLAINED VARIANCE BY COMPONENT")
        for i in range(min(n_components_summary, len(results['explained_variance_ratio']))):
            print(f"\n   PC{i+1}:")
            print(f"      Explained Variance Ratio: {results['explained_variance_ratio'][i]:.4f} ({results['explained_variance_ratio'][i]*100:.2f}%)")
            print(f"      Cumulative Variance Ratio: {results['cumulative_variance_ratio'][i]:.4f} ({results['cumulative_variance_ratio'][i]*100:.2f}%)")
        
        print("\n2. COMPONENTS SUMMARY")
        n_components_95 = np.argmax(results['cumulative_variance_ratio'] >= 0.95) + 1
        print(f"\n   Number of components explaining 95% variance: {n_components_95}")
        
        print("\n3. PRINCIPAL COMPONENT LOADINGS (PC1)")
        loadings_pc1 = PCAAnalysis.get_component_loadings(results, 0)
        print(loadings_pc1.to_string(index=False))
        
        print("\n4. INTERPRETATION")
        print(f"\n   - First principal component explains {results['explained_variance_ratio'][0]*100:.2f}% of the variance")
        print(f"   - Top 2 components explain {results['cumulative_variance_ratio'][1]*100:.2f}% of the variance")
        print(f"   - {n_components_95} components are needed to explain 95% of the variance")
        
        print("\n" + "="*100)