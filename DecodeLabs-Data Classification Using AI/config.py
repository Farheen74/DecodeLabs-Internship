"""
Configuration settings for the data classification project
"""

# Data settings
DATA_DIR = "data"
MODELS_DIR = "models"
SAMPLE_DATA_FILE = "data/iris_classification_data.csv"

# Model settings
TEST_SIZE = 0.2  # 20% for testing, 80% for training
RANDOM_STATE = 42
MODEL_TYPE = "logistic_regression"  # Options: logistic_regression, random_forest, svm
SAVED_MODEL_PATH = "models/classifier_model.pkl"

# Training settings
VERBOSE = True
