
import json
from pathlib import Path
from flask import Flask, render_template, request

app = Flask(__name__)

# Use an absolute path so the data loads regardless
# of where the application is started.
DATA_FILE = Path(__file__).resolve().parent / "data" / "clubs.json"


def load_clubs():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return []


def search_clubs(clubs, query):
    # Ignore capitalization and extra spaces for easier searching.
    query = query.strip().lower()

    return [
        club for club in clubs
        if query in club["name"].lower()
    ]


@app.route("/")
def home():
    clubs = load_clubs()
    query = request.args.get("search", "")
    clubs = search_clubs(clubs, query)

    return render_template("index.html", clubs=clubs, query=query)


if __name__ == "__main__":
    app.run()
