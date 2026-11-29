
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
    query = query.strip().lower()

    return [
        club for club in clubs
        if query in club["name"].lower()
    ]


def filter_clubs(clubs, category):
    if not category:
        return clubs

    return [
        club for club in clubs
        if club["category"] == category
    ]


@app.route("/")
def home():
    clubs = load_clubs()
    query = request.args.get("search", "")
    category = request.args.get("category", "")

    # Generate categories before filtering so every
    # category remains available in the dropdown.
    categories = sorted({club["category"] for club in clubs})

    clubs = search_clubs(clubs, query)
    clubs = filter_clubs(clubs, category)

    return render_template(
        "index.html",
        clubs=clubs,
        query=query,
        category=category,
        categories=categories
    )


if __name__ == "__main__":
    app.run()
