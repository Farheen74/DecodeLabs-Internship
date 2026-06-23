"""
Data handling utilities for loading, preprocessing, and splitting data
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import os


def load_data(filepath):
    """
    Load dataset from CSV file
    
    Args:
        filepath (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: Loaded dataset
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset file not found: {filepath}")
    
    data = pd.read_csv(filepath)
    return data


def explore_data(data):
    """
    Explore and display basic information about the dataset
    
    Args:
        data (pd.DataFrame): Input dataset
        
    Returns:
        dict: Dictionary containing data exploration information
    """
    exploration_info = {
        'shape': data.shape,
        'columns': data.columns.tolist(),
        'data_types': data.dtypes.to_dict(),
        'missing_values': data.isnull().sum().to_dict(),
        'summary_stats': data.describe().to_dict(),
        'class_distribution': data.iloc[:, -1].value_counts().to_dict() if len(data.columns) > 0 else {}
    }
    
    return exploration_info


def preprocess_data(data, target_column=None):
    """
    Preprocess the dataset by handling missing values and encoding
    
    Args:
        data (pd.DataFrame): Input dataset
        target_column (str): Name of the target column (if None, uses last column)
        
    Returns:
        tuple: (features_df, target_series)
    """
    # Handle missing values
    data = data.fillna(data.mean(numeric_only=True))

    # Drop completely unnamed/index columns (like 'Unnamed: 0') if present
    unnamed_cols = [c for c in data.columns if str(c).lower().startswith('unnamed')]
    if unnamed_cols:
        data = data.drop(columns=unnamed_cols)

    # If target_column provided, use it
    if target_column is not None and target_column in data.columns:
        X = data.drop(columns=[target_column])
        y = data[target_column]
        return X, y

    # Common target column names to look for
    possible_targets = ['target', 'target_name', 'species', 'species_name', 'label']
    found_target = None
    for t in possible_targets:
        if t in data.columns:
            found_target = t
            break

    if found_target is not None:
        # Use the found target column and drop other target-like columns
        y = data[found_target]
        # Drop any other columns that are clearly target encodings (e.g., both 'target' and 'target_name')
        drop_cols = [c for c in data.columns if c == found_target or c in possible_targets]
        # Keep feature columns only
        X = data.drop(columns=drop_cols)
        return X, y

    # Fallback: assume last column is the target
    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    return X, y


def split_data(X, y, test_size=0.2, random_state=42):
    """
    Split data into training and testing sets
    
    Args:
        X (pd.DataFrame): Features
        y (pd.Series): Target variable
        test_size (float): Proportion of data to use for testing
        random_state (int): Random state for reproducibility
        
    Returns:
        tuple: (X_train, X_test, y_train, y_test)
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    return X_train, X_test, y_train, y_test


def scale_features(X_train, X_test):
    """
    Standardize features using StandardScaler
    
    Args:
        X_train (pd.DataFrame): Training features
        X_test (pd.DataFrame): Testing features
        
    Returns:
        tuple: (X_train_scaled, X_test_scaled, scaler)
    """
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    return X_train_scaled, X_test_scaled, scaler


def get_data_summary(data):
    """
    Print a comprehensive summary of the dataset
    
    Args:
        data (pd.DataFrame): Input dataset
    """
    print("\n" + "="*50)
    print("DATASET SUMMARY")
    print("="*50)
    print(f"\nDataset Shape: {data.shape}")
    print(f"Rows: {data.shape[0]}, Columns: {data.shape[1]}")
    print(f"\nColumn Names:\n{data.columns.tolist()}")
    print(f"\nData Types:\n{data.dtypes}")
    print(f"\nMissing Values:\n{data.isnull().sum()}")
    print(f"\nFirst 5 rows:\n{data.head()}")
    print(f"\nStatistical Summary:\n{data.describe()}")
    print("="*50 + "\n")
