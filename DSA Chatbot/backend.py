from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "YOUR_API_KEY"
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={"YOUR_API_KEY"}"

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "system_instruction": {
            "role": "system",
            "parts": [
                {
                    "text": "You are a Data Structure and Algorithms instructor. Give answers short. If irrelevant, reply 'you dumb keep quiet'."
                }
            ]
        }
    }

    try:
        response = requests.post(GEMINI_URL, json=payload)
        data = response.json()

        ai_text = (
            data.get("candidates", [{}])[0]
            .get("content", {})
            .get("parts", [{}])[0]
            .get("text", "Error: No response")
        )

        return jsonify({"reply": ai_text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(port=3000, debug=True)