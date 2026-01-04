from flask import Flask, request, jsonify, render_template
from nlp.web_knowledge import get_answer

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    question = data.get("message", "")
    reply = get_answer(question)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
