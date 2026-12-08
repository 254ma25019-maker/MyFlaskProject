"""My Flask Web Application - beginner-friendly Flask app."""
import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BACKEND_DIR, "database", "database.db")

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "frontend", "templates"),
    static_folder=os.path.join(BASE_DIR, "frontend", "static"),
)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")


def init_db():
    """Create the database folder and contacts table if they don't exist."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )"""
        )


@app.route("/")
def home():
    return render_template("index.html", active="home")


@app.route("/about")
def about():
    return render_template("about.html", active="about")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        # Server-side validation (never trust only the browser)
        errors = []
        if len(name) < 2 or len(name) > 100:
            errors.append("Name must be between 2 and 100 characters.")
        if "@" not in email or "." not in email.split("@")[-1] or len(email) > 255:
            errors.append("Please enter a valid email address.")
        if len(message) < 10 or len(message) > 1000:
            errors.append("Message must be between 10 and 1000 characters.")

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("contact.html", active="contact",
                                   name=name, email=email, message=message), 400

        try:
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(
                    "INSERT INTO contacts (name, email, message, created_at) VALUES (?, ?, ?, ?)",
                    (name, email, message, datetime.now().isoformat(timespec="seconds")),
                )
        except sqlite3.Error as exc:
            app.logger.error("Database error: %s", exc)
            flash("Sorry, we could not save your message. Please try again.", "error")
            return render_template("contact.html", active="contact"), 500

        flash(f"Thank you, {name}! Your message has been sent successfully.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html", active="contact")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("index.html", active="home",
                           error_message="404 - Page not found."), 404


@app.errorhandler(500)
def server_error(error):
    return render_template("index.html", active="home",
                           error_message="500 - Something went wrong on the server."), 500


init_db()

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get("FLASK_DEBUG") == "1",
    )
