# 🤖 Data Classification Using AI - Web App

Iris flower classification system with an interactive web interface powered by Flask and scikit-learn.

## Quick Setup

**Prerequisites**: Python 3.7+

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
python app.py
```

Browser opens automatically to `http://localhost:5000` → Done! ✅

## How to Use

1. **Generate Data** - Click the blue button to create sample iris dataset (150 flowers)
2. **Train Model** - Choose algorithm type, click train, view performance metrics
3. **Predict** - Enter flower measurements (4 values), get species prediction

## Features

- 🌐 **Web Interface** - Beautiful, responsive design
- 🤖 **3 ML Algorithms** - Logistic Regression, Random Forest, SVM
- 📊 **Live Metrics** - Accuracy, Precision, Recall, F1-Score
- ⚡ **Auto Browser Launch** - Opens automatically on startup
- 💾 **Model Persistence** - Saves trained models

## Configuration

Edit `config.py` to customize model settings:

```python
TEST_SIZE = 0.2                    # Train/test split ratio
MODEL_TYPE = "logistic_regression" # 'random_forest' or 'svm'
```

## Dataset

**Iris Dataset**: 150 flowers with 4 features (sepal/petal length & width) across 3 species

## Project Structure

```
DecodeLabs-Data Classification Using AI/
├── app.py                 ← Main Flask app
├── templates/index.html   ← Web interface
├── static/               ← CSS & JavaScript
├── utils/                ← Data & model utilities
├── scripts/              ← Standalone scripts
├── data/                 ← Sample datasets
└── models/               ← Saved models
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Browser doesn't open | Go to `http://localhost:5000` manually |
| Port 5000 in use | Stop other apps, or restart Flask |
| Missing dependencies | Run `pip install -r requirements.txt` |
| Need help? | See **GETTING_STARTED.md** for detailed guide |

---

**Built with**: Flask, scikit-learn, pandas, numpy | **Created**: June 2026
