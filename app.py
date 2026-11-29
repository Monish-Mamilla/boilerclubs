
import json
from pathlib import Path
from flask import Flask, render_template

app = Flask(__name__)

# Use an absolute path so the data loads regardless
# of the directory from which the application is started.
DATA_FILE = Path(__file__).resolve().parent / "data" / "clubs.json"


def load_clubs():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return []


@app.route("/")
def home():
    clubs = load_clubs()
    return render_template("index.html", clubs=clubs)


if __name__ == "__main__":
    app.run()
