from flask import Flask, render_template, request, jsonify
from google import genai
import os

app = Flask(__name__)

# Use environment variable for safety
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are a strict priority classification system.

Classify the given text into ONLY one of:

critical
high
medium
low

Rules:
- Output exactly one lowercase word
- No explanation
- No punctuation
- No extra text
"""

def classify_priority(text):
    response = client.models.generate_content(
        model="models/gemini-flash-latest",
        contents=SYSTEM_PROMPT + "\n\nText:\n" + text,
        config={
            "temperature": 0,
            "max_output_tokens": 5
        }
    )
    return response.text.strip().lower()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/classify", methods=["POST"])
def classify():
    text = request.json.get("text")
    result = classify_priority(text)
    return jsonify({"priority": result})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
