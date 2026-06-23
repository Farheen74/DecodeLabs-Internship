"""
Generate sample dataset for classification task
Using the famous Iris dataset
"""

import os
import pandas as pd
from sklearn.datasets import load_iris


def generate_sample_data():
    """
    Generate and save sample iris dataset
    """
    # Load iris dataset
    iris = load_iris()
    
    # Create DataFrame
    df = pd.DataFrame(iris.data, columns=iris.feature_names)
    df['target'] = iris.target
    df['target_name'] = df['target'].map({
        0: 'setosa',
        1: 'versicolor',
        2: 'virginica'
    })
    
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    # Save to CSV
    output_path = 'data/iris_classification_data.csv'
    df.to_csv(output_path, index=False)
    
    print(f"Sample data generated and saved to: {output_path}")
    print(f"\nDataset Info:")
    print(f"Shape: {df.shape}")
    print(f"\nFirst 5 rows:")
    print(df.head())
    print(f"\nClass distribution:")
    print(df['target_name'].value_counts())
    
    return df


if __name__ == "__main__":
    generate_sample_data()
