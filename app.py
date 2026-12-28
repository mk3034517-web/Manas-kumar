import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app)  # ताकि आपकी HTML वेबसाइट/ऐप इस सर्वर से बात कर सके

# Environment variable से API key लें (कोड में सीधे न लिखें)
API_KEY = os.environ.get"AQ.Ab8RN6LfvFrTHbIrh5h9mRjHZvGkDQHPFFsZqazV3n-rAwvxTw"
client = genai.Client(api_key=API_KEY) if API_KEY else genai.Client()

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"reply": "कृपया कोई मैसेज लिखें।"}), 400

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message,
        )
        return jsonify({"reply": response.text or "कोई जवाब नहीं मिला।"})
    except Exception as e:
        return jsonify({"reply": f"सर्वर एरर: {str(e)}"}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
