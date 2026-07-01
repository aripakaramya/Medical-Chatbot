from flask import Flask, render_template, request, jsonify
from chatbot_engine import get_response

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Chat API
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"response": "Please enter a message."})

    user_message = data["message"]

    bot_response = get_response(user_message)

    return jsonify({
        "response": bot_response
    })

# Run Flask App
if __name__ == "__main__":
    app.run(debug=True)