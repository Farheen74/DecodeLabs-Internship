"""
Script to evaluate a trained classification model on test data
"""

import sys
import os
import numpy as np

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.data_handler import load_data, preprocess_data, split_data, scale_features
from utils.model_utils import load_model, evaluate_model, print_evaluation_results
import config


def evaluate_saved_model():
    """
    Load a saved model and evaluate it on test data
    """
    print("\n" + "="*70)
    print("MODEL EVALUATION")
    print("="*70)
    
    # Load data
    print("\n[Step 1] Loading dataset...")
    data = load_data(config.SAMPLE_DATA_FILE)
    print("✓ Dataset loaded!")
    
    # Preprocess data
    print("\n[Step 2] Preprocessing data...")
    X, y = preprocess_data(data)
    print("✓ Data preprocessed!")
    
    # Split data
    print("\n[Step 3] Splitting data...")
    X_train, X_test, y_train, y_test = split_data(
        X, y,
        test_size=config.TEST_SIZE,
        random_state=config.RANDOM_STATE
    )
    print("✓ Data split!")
    
    # Scale features
    print("\n[Step 4] Scaling features...")
    X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)
    print("✓ Features scaled!")
    
    # Load model
    print("\n[Step 5] Loading trained model...")
    if not os.path.exists(config.SAVED_MODEL_PATH):
        print(f"✗ Model not found at {config.SAVED_MODEL_PATH}")
        print("Please run train_model.py first!")
        return
    
    model = load_model(config.SAVED_MODEL_PATH)
    print(f"✓ Model loaded: {model.__class__.__name__}")
    
    # Evaluate
    print("\n[Step 6] Evaluating model...")
    metrics = evaluate_model(model, X_test_scaled, y_test)
    print_evaluation_results(metrics)
    
    # Additional analysis
    print("\n[Step 7] Additional Analysis...")
    y_pred = model.predict(X_test_scaled)
    
    print(f"\nPrediction Analysis:")
    print(f"Total test samples: {len(y_test)}")
    print(f"Correct predictions: {np.sum(y_pred == y_test)}")
    print(f"Incorrect predictions: {np.sum(y_pred != y_test)}")
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    evaluate_saved_model()
