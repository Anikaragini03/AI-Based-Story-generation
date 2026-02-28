# backend/app.py
from flask import Flask, request, jsonify
from story_generator import create_paragraph
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow frontend requests

@app.route("/generate", methods=["POST"])
def generate_story():
    data = request.get_json()
    seed_word = data.get("seed_word", "").strip().lower()
    
    if not seed_word:
        return jsonify({"error": "Please provide a seed word."}), 400

    story = create_paragraph(seed_word)
    return jsonify({"story": story})

if __name__ == "__main__":
    app.run(debug=True)
