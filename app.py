from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

DB_DIR = "data"
DB_PATH = os.path.join(DB_DIR, "tracker.db")

os.makedirs(DB_DIR, exist_ok=True)

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS updates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            note TEXT
        )
    """)

    if request.method == "POST":
        note = request.form.get("note").strip()
        if note:
            cursor.execute(
                "INSERT INTO updates (date, note) VALUES (?, ?)",
                (datetime.now().strftime("%d %b %Y"), note)
            )
            conn.commit()
        return redirect("/")

    cursor.execute("SELECT * FROM updates ORDER BY id DESC")
    updates = cursor.fetchall()
    conn.close()

    return render_template("index.html", updates=updates)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

