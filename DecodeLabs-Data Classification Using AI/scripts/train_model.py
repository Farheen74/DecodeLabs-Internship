"""
Main script to train a classification model
Demonstrates the complete workflow: data loading, preprocessing, training, and evaluation
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.data_handler import (
    load_data, explore_data, preprocess_data, split_data, scale_features, get_data_summary
)
from utils.model_utils import (
    get_model, train_model, evaluate_model, print_evaluation_results, save_model
)
import config


def main():
    """
    Main training pipeline
    """
    print("\n" + "="*70)
    print("DATA CLASSIFICATION MODEL TRAINING")
    print("="*70)
    
    # Step 1: Load data
    print("\n[Step 1] Loading dataset...")
    try:
        data = load_data(config.SAMPLE_DATA_FILE)
        print(f"✓ Dataset loaded successfully!")
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print("\nGenerating sample data first...")
        os.system("python scripts/generate_sample_data.py")
        data = load_data(config.SAMPLE_DATA_FILE)
    
    # Step 2: Explore data
    print("\n[Step 2] Exploring dataset...")
    get_data_summary(data)
    exploration_info = explore_data(data)
    print(f"✓ Dataset exploration completed!")
    print(f"  - Classes: {list(exploration_info['class_distribution'].keys())}")
    
    # Step 3: Preprocess data
    print("\n[Step 3] Preprocessing data...")
    X, y = preprocess_data(data)
    print(f"✓ Data preprocessing completed!")
    print(f"  - Features shape: {X.shape}")
    print(f"  - Target shape: {y.shape}")
    
    # Step 4: Split data
    print("\n[Step 4] Splitting data into training and testing sets...")
    X_train, X_test, y_train, y_test = split_data(
        X, y,
        test_size=config.TEST_SIZE,
        random_state=config.RANDOM_STATE
    )
    print(f"✓ Data splitting completed!")
    print(f"  - Training set size: {X_train.shape[0]} samples")
    print(f"  - Testing set size: {X_test.shape[0]} samples")
    print(f"  - Train/Test split ratio: {1-config.TEST_SIZE:.0%}/{config.TEST_SIZE:.0%}")
    
    # Step 5: Scale features
    print("\n[Step 5] Scaling features...")
    X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)
    print(f"✓ Feature scaling completed!")
    print(f"  - Scaler: StandardScaler")
    
    # Step 6: Create model
    print(f"\n[Step 6] Creating {config.MODEL_TYPE} model...")
    model = get_model(config.MODEL_TYPE, config.RANDOM_STATE)
    print(f"✓ Model created: {model.__class__.__name__}")
    
    # Step 7: Train model
    print(f"\n[Step 7] Training model...")
    model = train_model(model, X_train_scaled, y_train, verbose=config.VERBOSE)
    print(f"✓ Model training completed!")
    
    # Step 8: Evaluate model
    print(f"\n[Step 8] Evaluating model...")
    metrics = evaluate_model(model, X_test_scaled, y_test)
    print_evaluation_results(metrics)
    
    # Step 9: Save model
    print(f"\n[Step 9] Saving model...")
    os.makedirs(config.MODELS_DIR, exist_ok=True)
    save_model(model, config.SAVED_MODEL_PATH)
    print(f"✓ Model saved successfully!")
    
    # Summary
    print("\n" + "="*70)
    print("TRAINING SUMMARY")
    print("="*70)
    print(f"\nModel: {config.MODEL_TYPE}")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall: {metrics['recall']:.4f}")
    print(f"F1-Score: {metrics['f1_score']:.4f}")
    print(f"\nModel saved to: {config.SAVED_MODEL_PATH}")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
