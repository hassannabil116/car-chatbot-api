from flask import Flask, request, jsonify
from chatbot import get_car_response

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message")

    response = get_car_response(user_input)

    return jsonify(response)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)