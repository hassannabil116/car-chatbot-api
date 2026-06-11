from flask import Flask, request, jsonify
from app.chatbot import get_car_response

app = Flask(__name__)


# 🩺 Health Check Endpoint (مهم في الشركات)
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "message": "Car AI API is running"
    })


# 🤖 Chat Endpoint
@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json()

        # التأكد إن فيه message
        if not data or "message" not in data:
            return jsonify({
                "success": False,
                "error": "message field is required"
            }), 400

        user_message = data["message"]

        # جلب الرد من الـ chatbot
        result = get_car_response(user_message)

        # response النهائي (شكل شركات)
        return jsonify({
            "success": True,
            "data": {
                "problem": result["problem"],
                "danger": result["danger"],
                "solution": result["solution"],
                "confidence": result["confidence"],
                "response": result.get("response", "")
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# 🚀 تشغيل السيرفر
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)