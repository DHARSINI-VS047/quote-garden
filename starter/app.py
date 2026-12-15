r"""Quote Generator with History (starter). Complete every TODO, then delete the TODO comments.

Run it:
    Windows:        python -m venv .venv
                    .venv\Scripts\python -m pip install -r requirements.txt
                    .venv\Scripts\python app.py
    macOS / Linux:  python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python app.py
Use the practice API instead of the real one (see api_notes.md):
    PowerShell:     $env:QUOTES_API = "http://127.0.0.1:5055/quotes/random"; .venv\Scripts\python app.py
    macOS / Linux:  QUOTES_API=http://127.0.0.1:5055/quotes/random .venv/bin/python app.py
"""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

import requests
from flask import Flask, jsonify

QUOTES_API = os.environ.get("QUOTES_API", "https://dummyjson.com/quotes/random")
TIMEOUT_SECONDS = 5
DB_PATH = Path(__file__).with_name("quotes.db")

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                author TEXT NOT NULL,
                fetched_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE (text, author)
            )
        """)


def fetch_quote():
    """Returns {"text": ..., "author": ...}. Raises an exception if the API fails in any way."""
    response = requests.get(QUOTES_API, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict):
        raise ValueError("The quotes API returned an unexpected response.")
    quote_text = data.get("quote")
    author = data.get("author")
    if not isinstance(quote_text, str) or not quote_text.strip():
        raise ValueError("The quotes API did not provide quote text.")
    if not isinstance(author, str) or not author.strip():
        raise ValueError("The quotes API did not provide an author.")
    return {"text": quote_text.strip(), "author": author.strip()}


def save_quote(quote):
    with closing(get_db()) as conn, conn:
        conn.execute(
            "INSERT OR IGNORE INTO history (text, author) VALUES (?, ?)",
            (quote["text"], quote["author"]),
        )


def last_quotes(limit=10):
    with closing(get_db()) as conn:
        rows = conn.execute(
            "SELECT id, text, author, fetched_at FROM history "
            "ORDER BY id DESC LIMIT ?", (max(0, int(limit)),)
        ).fetchall()
        return [dict(row) for row in rows]


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/api/quote")
def new_quote():
    try:
        quote = fetch_quote()
    except (requests.RequestException, ValueError) as err:
        app.logger.warning("quotes API failed: %s", err)
        return jsonify({"error": "We could not get a new quote right now. Please try again.", "history": last_quotes()}), 502
    save_quote(quote)
    return jsonify({"quote": quote, "history": last_quotes()})


@app.get("/api/history")
def history():
    return jsonify(last_quotes())


init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False, port=int(os.environ.get("PORT", "5000")))
