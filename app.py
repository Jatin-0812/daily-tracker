from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import date

app = Flask(__name__)
DB = "data/tracker.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS updates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day TEXT,
            note TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def index():
    init_db()
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    if request.method == "POST":
        note = request.form["note"]
        c.execute("INSERT INTO updates VALUES (NULL, ?, ?)",
                  (str(date.today()), note))
        conn.commit()
        return redirect("/")

    c.execute("SELECT * FROM updates ORDER BY id DESC")
    data = c.fetchall()
    conn.close()
    return render_template("index.html", updates=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

