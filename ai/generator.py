from flask import Flask, request, jsonify, render_template
import pickle
import json
import random

from nlp.preprocess import clean_text

app = Flask(__name__)

# Load trained intent model
model = pickle.load(open("models/intent_model.pkl", "rb"))
vectorizer = pickle.load(open("models/vectorizer.pkl", "rb"))

with open("data/intents.json", "r") as f:
    intents = json.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    cleaned = clean_text(user_message)
    X = vectorizer.transform([cleaned])
    intent = model.predict(X)[0]

    for i in intents["intents"]:
        if i["tag"] == intent:
            return jsonify({
                "reply": random.choice(i["responses"])
            })

    # Safe fallback (never nonsense)
    return jsonify({
        "reply": "Sorry, I am trained only for limited questions like greetings."
    })

if __name__ == "__main__":
    app.run(debug=True)
