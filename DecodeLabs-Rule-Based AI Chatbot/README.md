ChatGPT Lite — Rule-Based AI Chatbot

A tiny Flask web chatbot using simple rule-based replies.

Quick start

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the app:

```bash
python app.py
```

Open http://127.0.0.1:5000 if the browser doesn't open automatically.

Examples: "hello", "tell me a joke", "define AI".

Files: `app.py`, `templates/`, `static/`, `requirements.txt`.

Edit response rules in `app.py` under `chatbot_response()`.