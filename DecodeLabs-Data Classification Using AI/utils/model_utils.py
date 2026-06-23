"""
Model utilities for training and evaluating classification models
"""

import pickle
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score
)


def get_model(model_type='logistic_regression', random_state=42):
    """
    Create and return a classification model
    
    Args:
        model_type (str): Type of model to create
                         Options: 'logistic_regression', 'random_forest', 'svm'
        random_state (int): Random state for reproducibility
        
    Returns:
        model: Initialized classification model
    """
    if model_type == 'logistic_regression':
        model = LogisticRegression(random_state=random_state, max_iter=1000)
    elif model_type == 'random_forest':
        model = RandomForestClassifier(
            n_estimators=100,
            random_state=random_state,
            n_jobs=-1
        )
    elif model_type == 'svm':
        model = SVC(kernel='rbf', random_state=random_state, probability=True)
    else:
        raise ValueError(f"Unknown model type: {model_type}")
    
    return model


def train_model(model, X_train, y_train, verbose=True):
    """
    Train the classification model
    
    Args:
        model: Classification model instance
        X_train (array-like): Training features
        y_train (array-like): Training target values
        verbose (bool): Whether to print training information
        
    Returns:
        model: Trained model
    """
    if verbose:
        print(f"\nTraining {model.__class__.__name__}...")
    
    model.fit(X_train, y_train)
    
    if verbose:
        print(f"Training completed!")
    
    return model


def evaluate_model(model, X_test, y_test, y_pred=None):
    """
    Evaluate model performance on test data
    
    Args:
        model: Trained classification model
        X_test (array-like): Test features
        y_test (array-like): Test target values
        y_pred (array-like): Predicted values (if None, will be computed)
        
    Returns:
        dict: Dictionary containing various evaluation metrics
    """
    if y_pred is None:
        y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
    recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
    f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
    
    metrics = {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1_score': f1,
        'confusion_matrix': confusion_matrix(y_test, y_pred),
        'classification_report': classification_report(y_test, y_pred)
    }
    
    # Try to compute ROC-AUC for binary classification
    try:
        if len(np.unique(y_test)) == 2:
            y_pred_proba = model.predict_proba(X_test)[:, 1]
            metrics['roc_auc'] = roc_auc_score(y_test, y_pred_proba)
    except:
        pass
    
    return metrics


def print_evaluation_results(metrics):
    """
    Print evaluation metrics in a formatted way
    
    Args:
        metrics (dict): Dictionary containing evaluation metrics
    """
    print("\n" + "="*50)
    print("MODEL EVALUATION RESULTS")
    print("="*50)
    print(f"\nAccuracy:  {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall:    {metrics['recall']:.4f}")
    print(f"F1-Score:  {metrics['f1_score']:.4f}")
    
    if 'roc_auc' in metrics:
        print(f"ROC-AUC:   {metrics['roc_auc']:.4f}")
    
    print(f"\nConfusion Matrix:\n{metrics['confusion_matrix']}")
    print(f"\nClassification Report:\n{metrics['classification_report']}")
    print("="*50 + "\n")


def save_model(model, filepath):
    """
    Save trained model to a file
    
    Args:
        model: Trained model to save
        filepath (str): Path to save the model
    """
    with open(filepath, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to {filepath}")


def load_model(filepath):
    """
    Load a trained model from a file
    
    Args:
        filepath (str): Path to the saved model
        
    Returns:
        model: Loaded model
    """
    with open(filepath, 'rb') as f:
        model = pickle.load(f)
    print(f"Model loaded from {filepath}")
    return model
