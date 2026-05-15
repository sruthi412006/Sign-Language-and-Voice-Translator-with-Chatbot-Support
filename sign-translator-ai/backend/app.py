from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests

from text_to_sign import text_to_sign
from tts import text_to_speech
from voice import voice_to_text

app = Flask(__name__)
CORS(app)

# 🔑 GROQ API KEY
GROQ_API_KEY = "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"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


# 🏠 HOME
@app.route("/")
def home():
    return "Backend is running!"


# 🔤 TEXT → SIGN
@app.route("/text-to-sign", methods=["POST"])
def text_sign():
    try:
        data = request.get_json()

        text = data.get("text", "")
        language = data.get("language", "asl")

        print("TEXT:", text)
        print("LANGUAGE:", language)

        result = text_to_sign(text, language)

        return jsonify({"signs": result})

    except Exception as e:
        print("Text-to-Sign Error:", str(e))
        return jsonify({"error": str(e)}), 500


# 🎤 VOICE → TEXT
@app.route("/voice", methods=["GET"])
def voice():
    try:
        result = voice_to_text()
        return jsonify({"text": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 🔊 TEXT → VOICE
@app.route("/tts", methods=["POST"])
def tts():
    try:
        data = request.get_json()
        text = data.get("text", "")

        text_to_speech(text)

        return jsonify({"status": "done"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 🤖 GROQ CHATBOT
@app.route("/chat", methods=["POST"])
def chat():
    try:
        if not GROQ_API_KEY or GROQ_API_KEY == "YOUR_GROQ_API_KEY":
            return jsonify({"reply": "⚠️ Groq API key not set"}), 500

        data = request.get_json()
        message = data.get("message", "")

        if not message:
            return jsonify({"reply": "Please enter a message"}), 400

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        # ✅ Correct messages format
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a friendly AI assistant for a Sign Language Translator website. "
                    "Answer naturally like ChatGPT. Keep it short and conversational."
                )
            },
            {
                "role": "user",
                "content": message
            }
        ]

        # ✅ Correct payload (only one)
        payload = {
            "model": "llama-3.1-8b-instant",
            "messages": messages,
            "temperature": 0.8
        }

        response = requests.post(GROQ_URL, headers=headers, json=payload)
        result = response.json()

        reply = result["choices"][0]["message"]["content"]

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"}), 500

        response = requests.post(GROQ_URL, headers=headers, json=payload)
        result = response.json()

        print("GROQ RESPONSE:", result)

        # ✅ SAFE CHECK
        if "choices" not in result:
            return jsonify({
                "reply": f"API Error: {result.get('error', result)}"
            })

        reply = result["choices"][0]["message"]["content"]

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": f"Server Error: {str(e)}"}), 500


# 📁 STATIC FILES
@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)


# ▶ RUN SERVER
if __name__ == "__main__":
    app.run(debug=True)