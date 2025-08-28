"""
Library Management System
CS-304 Mini Project - Semester 5
Team: 21CS112, 21CS128, 21CS145
"""

import os
import sqlite3
from flask import Flask, request, render_template, redirect, session, jsonify, abort
from werkzeug.security import generate_password_hash, check_password_hash

from config import Config
from utils import calculate_fine, format_date, require_role

app = Flask(__name__)
app.config.from_object(Config)


def get_db():
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            return render_template("login.html", error="Both fields are required")

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            return redirect("/dashboard")

        return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        email = request.form.get("email", "").strip()

        if len(username) < 3:
            return render_template("register.html", error="Username too short")
        if len(password) < 8:
            return render_template("register.html", error="Password must be 8+ characters")

        conn = get_db()
        existing = conn.execute(
            "SELECT id FROM users WHERE username = ?", (username,)
        ).fetchone()

        if existing:
            conn.close()
            return render_template("register.html", error="Username already taken")

        conn.execute(
            "INSERT INTO users (username, password, email, role) VALUES (?, ?, ?, ?)",
            (username, generate_password_hash(password), email, "student"),
        )
        conn.commit()
        conn.close()
        return redirect("/login")

    return render_template("register.html")


@app.route("/search")
def search():
    keyword = request.args.get("q", "").strip()

    if not keyword:
        return render_template("results.html", books=[], keyword="")

    conn = get_db()
    books = conn.execute(
        "SELECT * FROM books WHERE title LIKE ? OR author LIKE ? LIMIT 50",
        (f"%{keyword}%", f"%{keyword}%"),
    ).fetchall()
    conn.close()

    return render_template("results.html", books=books, keyword=keyword)


@app.route("/book/<int:book_id>")
def book_detail(book_id):
    conn = get_db()
    book = conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    conn.close()

    if book is None:
        abort(404)

    return render_template("book.html", book=book)


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/login")

    conn = get_db()
    issues = conn.execute(
        """SELECT i.*, b.title FROM issues i
           JOIN books b ON b.id = i.book_id
           WHERE i.user_id = ?""",
        (session["user_id"],),
    ).fetchall()
    conn.close()

    return render_template("dashboard.html", issues=issues)


@app.route("/admin/users")
@require_role("admin")
def all_users():
    conn = get_db()
    users = conn.execute("SELECT id, username, email, role FROM users").fetchall()
    conn.close()
    return jsonify([dict(u) for u in users])


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=Config.DEBUG, port=5000)
