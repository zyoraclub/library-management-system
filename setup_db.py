"""Create the database schema and seed initial data."""

import sqlite3
import os
from werkzeug.security import generate_password_hash

from config import Config

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    email    TEXT,
    role     TEXT NOT NULL DEFAULT 'student'
);

CREATE TABLE IF NOT EXISTS books (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    title     TEXT NOT NULL,
    author    TEXT NOT NULL,
    isbn      TEXT UNIQUE,
    available INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS issues (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id    INTEGER NOT NULL REFERENCES books(id),
    user_id    INTEGER NOT NULL REFERENCES users(id),
    issue_date TEXT NOT NULL,
    due_date   TEXT NOT NULL,
    returned   TEXT
);

CREATE INDEX IF NOT EXISTS idx_books_title ON books(title);
CREATE INDEX IF NOT EXISTS idx_issues_user ON issues(user_id);
"""

BOOKS = [
    ("Introduction to Algorithms", "Cormen", "9780262033848", 3),
    ("Clean Code", "Robert Martin", "9780132350884", 2),
    ("Operating System Concepts", "Silberschatz", "9781118063330", 5),
    ("Computer Networks", "Tanenbaum", "9780132126953", 4),
    ("Database System Concepts", "Korth", "9780073523323", 2),
    ("Artificial Intelligence", "Russell and Norvig", "9780136042594", 3),
]


def main():
    conn = sqlite3.connect(Config.DATABASE)
    conn.executescript(SCHEMA)

    admin_password = os.environ.get("ADMIN_PASSWORD")
    if admin_password:
        conn.execute(
            "INSERT OR IGNORE INTO users (username, password, email, role) VALUES (?,?,?,?)",
            ("admin", generate_password_hash(admin_password), "admin@college.edu.in", "admin"),
        )
    else:
        print("Set ADMIN_PASSWORD to create the admin account.")

    for book in BOOKS:
        conn.execute(
            "INSERT OR IGNORE INTO books (title, author, isbn, available) VALUES (?,?,?,?)",
            book,
        )

    conn.commit()
    conn.close()
    print(f"Database ready at {Config.DATABASE}")


if __name__ == "__main__":
    main()
