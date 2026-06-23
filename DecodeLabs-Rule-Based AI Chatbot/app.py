from flask import Flask, render_template, request, jsonify
from datetime import datetime
import random
import re
import webbrowser
import threading
import time

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    message = data.get("message", "")
    return jsonify({"reply": chatbot_response(message)})


def chatbot_response(message):
    text = message.lower().strip()

    if not text:
        return "Please type a question or greeting to start."

    if any(word in text for word in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
        return "Hello! I’m a rule-based assistant. How can I help you today?"

    elif "how are you" in text or "how are u" in text:
        return "I’m doing well, thank you. I use simple rules and decision logic to select my replies."

    elif "chatgpt" in text or "gpt" in text:
        return "I’m a lightweight chatbot built like ChatGPT in style, but I use predefined rules instead of a large language model."

    elif "ai" in text or "artificial intelligence" in text:
        return "AI is about using logic, data, and rules to make machines appear intelligent."

    elif "python" in text:
        return "Python is a great language for building chatbots and learning control flow."

    elif "help" in text:
        return "Ask me about AI, Python, date, time, or say 'bye' to end the chat."

    elif any(word in text for word in ["time", "current time"]):
        return "The current time is " + datetime.now().strftime("%I:%M %p")

    elif any(word in text for word in ["date", "today"]):
        return "Today's date is " + datetime.now().strftime("%d-%m-%Y")

    elif any(word in text for word in ["bye", "exit", "quit", "goodbye"]):
        return "Goodbye! It was nice chatting with you."

    elif "thank" in text:
        return "You’re welcome! I’m here to help."

    # Additional question handlers
    elif "your name" in text or "who are you" in text:
        return "I am ChatGPT Lite — a small rule-based chatbot."

    elif "joke" in text or "tell me a joke" in text:
        jokes = [
            "Why did the programmer quit his job? Because he didn't get arrays.",
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "Why was the computer tired? It had too many tabs open."
        ]
        return random.choice(jokes)

    elif text.startswith("define ") or text.startswith("what is "):
        # Offer a simple definition-style reply using the requested term
        term = text.replace("define ", "").replace("what is ", "").strip()
        if term:
            return f"Definition (rule-based): {term} — a concept you can look up for details."
        else:
            return "Tell me what term you'd like me to define."

    elif any(op in text for op in ['+', '-', '*', '/']) and all(c.isdigit() or c.isspace() or c in '+-*/().' for c in text):
        # Very small calculator for numeric expressions
        try:
            result = eval(text)
            return f"Calculation result: {result}"
        except Exception:
            return "I couldn't calculate that expression. Try a simple numeric expression like 2+2."

    elif "weather" in text:
        return "I can't fetch live weather here, but check your local weather app or website."

    elif "news" in text or "headlines" in text:
        return "I don't have live news access — try a news website or app for current headlines."

    elif "where are you" in text or "location" in text:
        return "I run locally on your machine when you start this app."

    elif "favorite" in text or "favourite" in text:
        return "I don't have personal preferences, but I do enjoy answering questions!"

    # More basic chatbot Q&A
    elif "what can you do" in text or "what are your features" in text:
        return "I answer simple questions about AI, Python, time, date, jokes, basic math and conversions."

    elif "what are you doing" in text or "what are you up to" in text:
        return "Right now, I'm listening to your questions and providing helpful responses using predefined rules and logic. I'm ready to chat about AI, Python, tell jokes, give you the time/date, or help with simple math!"

    # Simple Q&A pairs
    elif "what is coding" in text or "what is programming" in text:
        return "Coding is the process of writing instructions in a programming language that computers can execute to perform specific tasks."

    elif "what is a chatbot" in text or "what is chatbot" in text:
        return "A chatbot is a software program designed to simulate conversation with users through text or voice. I'm a rule-based chatbot!"

    elif "what is machine learning" in text or "what is ml" in text:
        return "Machine Learning is a subset of AI where systems learn patterns from data and improve their performance without being explicitly programmed."

    elif "what is deep learning" in text:
        return "Deep Learning uses artificial neural networks to process data and recognize patterns, inspired by how the human brain works."

    elif "what is natural language processing" in text or "what is nlp" in text:
        return "Natural Language Processing (NLP) is a field of AI that helps computers understand, interpret, and generate human language."

    elif "why are you called lite" in text:
        return "I'm called 'Lite' because I use simple rule-based responses instead of complex neural networks like large language models."

    elif "can you learn" in text:
        return "I don't learn from conversations — I use predefined rules. But more advanced AI systems can learn and improve from data."

    elif "are you real ai" in text or "are you real" in text:
        return "I'm rule-based AI, which is simpler than modern large language models. I follow predefined logic to respond to your questions."

    elif "who created you" in text or "who built you" in text:
        return "I was created as a learning project to demonstrate how rule-based chatbots work using Python and Flask!"

    elif "how to learn python" in text or "learn python" in text:
        return "Start with basics: syntax, control flow, functions, then practice small projects and use online tutorials."

    elif "how to make a chatbot" in text or "make a chatbot" in text:
        return "Basic steps: choose a language, implement rules or an ML model, create an interface, and iterate with tests."

    elif "how old" in text or "age" in text:
        return "I don't have an age — I'm a simple program that runs when you start this app."

    elif "languages" in text or "language do you" in text:
        return "I can understand English in this simple demo."

    elif "who created you" in text or "who made you" in text:
        return "This chatbot was created as a demo project — you can customize it further."

    elif text.startswith("spell "):
        word = text.replace("spell ", "").strip()
        if word:
            return ' '.join(list(word))
        return "Tell me a word to spell, for example: spell hello"

    elif text.startswith("synonym of "):
        term = text.replace("synonym of ", "").strip()
        return f"Synonym (simple): try looking up '{term}' on a thesaurus for accurate results."

    elif text.startswith("antonym of "):
        term = text.replace("antonym of ", "").strip()
        return f"Antonym (simple): try looking up '{term}' on a thesaurus for accurate results."

    elif ("km to miles" in text or "miles to km" in text) or re.search(r"\d+\s*(km|kilometer|kilometers|mi|mile|miles)\s*to\s*(km|kilometer|kilometers|mi|mile|miles)", text):
        m = re.search(r"(\d+(?:\.\d+)?)\s*(km|kilometer|kilometers|mi|mile|miles)\s*to\s*(km|kilometer|kilometers|mi|mile|miles)", text)
        if m:
            val = float(m.group(1))
            src = m.group(2)
            dst = m.group(3)
            if src.startswith("k") and dst.startswith("m"):
                return f"{val} km ≈ {val * 0.621371:.2f} miles"
            elif src.startswith("m") and dst.startswith("k"):
                return f"{val} miles ≈ {val / 0.621371:.2f} km"
            else:
                return "I can convert between kilometers and miles. Use formats like '10 km to miles' or 'convert 5 miles to km'."
        else:
            m2 = re.search(r"(\d+(?:\.\d+)?)", text)
            if m2:
                val = float(m2.group(1))
                if "km to miles" in text:
                    return f"{val} km ≈ {val * 0.621371:.2f} miles"
                else:
                    return f"{val} miles ≈ {val / 0.621371:.2f} km"
            return "Please provide a number to convert, e.g. '10 km to miles' or 'convert 10 km to miles'."

    elif text.startswith("who is ") or text.startswith("what is "):
        topic = text.replace("who is ", "").replace("what is ", "").strip()
        if topic:
            return f"{topic} is a topic you can explore — I'm a simple bot and don't have live info."
        return "Ask about a person or topic, for example: who is Ada Lovelace"

    else:
        return "I don’t know that yet. Try asking about AI, Python, time, or say 'help'."


def _open_browser_delayed(url, delay=1.0):
    time.sleep(delay)
    try:
        webbrowser.open_new(url)
    except Exception:
        pass

if __name__ == '__main__':
    # Open the UI in the default browser and run the server without the
    # debug reloader to avoid double-start and speed startup.
    threading.Thread(target=_open_browser_delayed, args=("http://127.0.0.1:5000", 1.0), daemon=True).start()
    app.run(debug=False, host='127.0.0.1', port=5000)
