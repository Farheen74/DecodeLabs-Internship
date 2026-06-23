"""
Flask web application for Data Classification Using AI
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import json
import pickle
import webbrowser
from threading import Timer

from utils.data_handler import load_data, preprocess_data, split_data, scale_features
from utils.model_utils import get_model, save_model, load_model
import config

app = Flask(__name__)
CORS(app)

# Global variables
model = None
scaler = None
model_trained = False

def load_existing_model():
    """Load existing model and scaler if they exist"""
    global model, scaler, model_trained
    
    if os.path.exists(config.SAVED_MODEL_PATH):
        try:
            import pickle
            model = load_model(config.SAVED_MODEL_PATH)
            
            # Validate model expects 4 features (for iris dataset)
            try:
                if hasattr(model, 'n_features_in_'):
                    if model.n_features_in_ != 4:
                        print(f"⚠️  Model expects {model.n_features_in_} features but iris has 4 features.")
                        print("Removing corrupted model...")
                        os.remove(config.SAVED_MODEL_PATH)
                        model = None
                        model_trained = False
                        scaler_path = config.SAVED_MODEL_PATH.replace('.pkl', '_scaler.pkl')
                        if os.path.exists(scaler_path):
                            os.remove(scaler_path)
                        return
            except Exception as e:
                print(f"Could not validate model: {e}")
            
            # Load scaler if it exists
            scaler_path = config.SAVED_MODEL_PATH.replace('.pkl', '_scaler.pkl')
            if os.path.exists(scaler_path):
                try:
                    with open(scaler_path, 'rb') as f:
                        scaler = pickle.load(f)
                    print(f"✓ Scaler loaded from {scaler_path}")
                except Exception as e:
                    print(f"Could not load scaler: {e}")
                    scaler = None
            
            model_trained = True
            print(f"✓ Existing model loaded from {config.SAVED_MODEL_PATH}")
        except Exception as e:
            print(f"Could not load existing model: {e}")
            model_trained = False

def open_browser():
    """Open the web browser automatically"""
    webbrowser.open('http://localhost:5000')

@app.route('/')
def index():
    """Render the home page"""
    return render_template('index.html', model_trained=model_trained)

@app.route('/api/train', methods=['POST'])
def train_model():
    """Train the classification model"""
    global model, scaler, model_trained
    
    try:
        # Get parameters from request
        data = request.json
        model_type = data.get('model_type', 'logistic_regression')
        test_size = float(data.get('test_size', 0.2))
        
        # Load data
        if not os.path.exists(config.SAMPLE_DATA_FILE):
            return jsonify({
                'success': False,
                'error': 'Sample data file not found. Please generate sample data first.'
            }), 400
        
        df = load_data(config.SAMPLE_DATA_FILE)
        X, y = preprocess_data(df)
        
        # Split data
        X_train, X_test, y_train, y_test = split_data(X, y, test_size=test_size, random_state=config.RANDOM_STATE)
        
        # Scale features - IMPORTANT: Create new scaler each time
        from sklearn.preprocessing import StandardScaler
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train model
        model = get_model(model_type=model_type, random_state=config.RANDOM_STATE)
        model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test_scaled)
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
        
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted')
        recall = recall_score(y_test, y_pred, average='weighted')
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        # Save model and scaler
        save_model(model, config.SAVED_MODEL_PATH)
        # Save scaler
        import pickle
        scaler_path = config.SAVED_MODEL_PATH.replace('.pkl', '_scaler.pkl')
        with open(scaler_path, 'wb') as f:
            pickle.dump(scaler, f)
        model_trained = True
        
        return jsonify({
            'success': True,
            'message': 'Model trained successfully!',
            'metrics': {
                'accuracy': round(accuracy, 4),
                'precision': round(precision, 4),
                'recall': round(recall, 4),
                'f1_score': round(f1, 4)
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/predict', methods=['POST'])
def predict():
    """Make predictions using the trained model"""
    global model, scaler, model_trained
    
    try:
        if not model_trained or model is None:
            return jsonify({
                'success': False,
                'error': 'Model not trained yet. Please train the model first.'
            }), 400
        
        # Get input data
        data = request.json
        features = data.get('features', [])
        
        if len(features) != 4:
            return jsonify({
                'success': False,
                'error': 'Expected 4 features (sepal length, sepal width, petal length, petal width)'
            }), 400
        
        # Make prediction
        import numpy as np
        
        try:
            input_data = np.array([features]).reshape(1, -1)
            
            # Use scaler if available, otherwise use raw data
            if scaler is not None:
                input_scaled = scaler.transform(input_data)
            else:
                input_scaled = input_data
            
            # Use model.classes_ to map prediction to label reliably
            prediction = model.predict(input_scaled)
            proba = None
            try:
                proba = model.predict_proba(input_scaled)
            except Exception:
                proba = None

            predicted_label = prediction[0]

            # If model provides class probabilities, pick the probability for the predicted class
            confidence = None
            if proba is not None:
                class_list = list(model.classes_)
                try:
                    idx = class_list.index(predicted_label)
                    confidence = float(proba[0][idx])
                except ValueError:
                    confidence = float(proba[0].max())

            # If label is numeric (0/1/2) or string, convert to readable species name
            try:
                # Prefer human-readable mapping if possible
                if str(predicted_label).lower() in ['setosa', 'versicolor', 'virginica']:
                    predicted_species = str(predicted_label).title()
                else:
                    # If numeric (including numpy types), try to map to standard names
                    import numpy as _np
                    if isinstance(predicted_label, (int, float)) or _np.issubdtype(type(predicted_label), _np.integer) or _np.issubdtype(type(predicted_label), _np.floating):
                        mapping = {0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'}
                        try:
                            predicted_species = mapping.get(int(predicted_label), str(predicted_label))
                        except Exception:
                            predicted_species = str(predicted_label)
                    else:
                        predicted_species = str(predicted_label)
            except Exception:
                predicted_species = str(predicted_label)
            
            return jsonify({
                'success': True,
                'prediction': predicted_species,
                'confidence': round(float(confidence) if confidence is not None else 0.0, 4)
            })
        
        except Exception as scale_error:
            # If scaler fails, try without scaling
            print(f"Scaler error: {scale_error}. Attempting prediction without scaling...")
            input_raw = np.array([features]).reshape(1, -1)
            prediction = model.predict(input_raw)
            proba_raw = None
            try:
                proba_raw = model.predict_proba(input_raw)
            except Exception:
                proba_raw = None

            predicted_label = prediction[0]
            confidence_raw = None
            if proba_raw is not None:
                class_list = list(model.classes_)
                try:
                    idx = class_list.index(predicted_label)
                    confidence_raw = float(proba_raw[0][idx])
                except ValueError:
                    confidence_raw = float(proba_raw[0].max())

            # Map predicted label to readable species
            try:
                if str(predicted_label).lower() in ['setosa', 'versicolor', 'virginica']:
                    predicted_species = str(predicted_label).title()
                else:
                    import numpy as _np
                    if isinstance(predicted_label, (int, float)) or _np.issubdtype(type(predicted_label), _np.integer) or _np.issubdtype(type(predicted_label), _np.floating):
                        mapping = {0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'}
                        try:
                            predicted_species = mapping.get(int(predicted_label), str(predicted_label))
                        except Exception:
                            predicted_species = str(predicted_label)
                    else:
                        predicted_species = str(predicted_label)
            except Exception:
                predicted_species = str(predicted_label)

            return jsonify({
                'success': True,
                'prediction': predicted_species,
                'confidence': round(float(confidence_raw) if confidence_raw is not None else 0.0, 4)
            })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/status', methods=['GET'])
def status():
    """Get the current status of the application"""
    global model_trained
    
    return jsonify({
        'model_trained': model_trained,
        'data_exists': os.path.exists(config.SAMPLE_DATA_FILE)
    })


@app.route('/api/model-info', methods=['GET'])
def model_info():
    """Return information about the currently loaded model for debugging"""
    global model, scaler, model_trained

    if not model_trained or model is None:
        return jsonify({'model_trained': False, 'message': 'No model loaded'})

    info = {'model_trained': True}
    try:
        info['classes'] = [str(c) for c in list(model.classes_)] if hasattr(model, 'classes_') else []
    except Exception:
        info['classes'] = []

    try:
        info['n_features_in_'] = int(model.n_features_in_) if hasattr(model, 'n_features_in_') else None
    except Exception:
        info['n_features_in_'] = None

    try:
        if scaler is not None:
            # scaler.mean_ length indicates number of features
            info['scaler_n_features'] = int(len(getattr(scaler, 'mean_', [])))
        else:
            info['scaler_n_features'] = None
    except Exception:
        info['scaler_n_features'] = None

    return jsonify(info)

@app.route('/api/generate-data', methods=['POST'])
def generate_data():
    """Generate sample data"""
    try:
        from scripts.generate_sample_data import generate_sample_data
        generate_sample_data()
        
        return jsonify({
            'success': True,
            'message': 'Sample data generated successfully!'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs(config.DATA_DIR, exist_ok=True)
    os.makedirs(config.MODELS_DIR, exist_ok=True)
    
    # Clean up potentially corrupted model files on startup
    import glob
    try:
        # Check all .pkl files in models directory
        model_files = glob.glob(os.path.join(config.MODELS_DIR, '*.pkl'))
        for model_file in model_files:
            try:
                import pickle
                with open(model_file, 'rb') as f:
                    test_model = pickle.load(f)
                    # Check if model expects 4 features
                    if hasattr(test_model, 'n_features_in_'):
                        if test_model.n_features_in_ != 4:
                            print(f"⚠️  Removing corrupted model: {model_file} (expects {test_model.n_features_in_} features)")
                            os.remove(model_file)
                            scaler_file = model_file.replace('.pkl', '_scaler.pkl')
                            if os.path.exists(scaler_file):
                                os.remove(scaler_file)
            except Exception as e:
                print(f"Could not validate {model_file}: {e}")
    except Exception as e:
        print(f"Cleanup error: {e}")
    
    # Load existing model if available
    load_existing_model()
    
    print("="*60)
    print("🤖 DATA CLASSIFICATION WEB APPLICATION")
    print("="*60)
    print("\nStarting Flask web application...")
    print("Opening browser in 2 seconds...")
    print("\n📍 If browser doesn't open, visit: http://localhost:5000")
    print("="*60 + "\n")
    
    # Open browser after a short delay
    timer = Timer(2.0, open_browser)
    timer.daemon = True
    timer.start()
    
    # Run the Flask app
    app.run(debug=True, host='localhost', port=5000, use_reloader=False)
