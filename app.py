from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

with open("bible_data.json") as f:
    bible = json.load(f)

def get_bible_response(query):
    query = query.lower()
    for book, verses in bible.items():
        for verse in verses:
            if query in verse["text"].lower():
                return f"{book} {verse['chapter']}:{verse['verse']} - {verse['text']}"
    return "Sorry, nothing found for that query."

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_input = data.get("message", "")
    response = get_bible_response(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run()
