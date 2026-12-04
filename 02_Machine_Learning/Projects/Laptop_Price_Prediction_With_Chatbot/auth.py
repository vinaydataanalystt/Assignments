"""
SQLite Authentication Module for Laptop Price Prediction App
Supports secure SHA-256 password hashing, user registration, and login verification.
"""

import hashlib
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def init_db(db_path: str = DB_PATH):
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                full_name TEXT NOT NULL,
                password_hash TEXT NOT NULL
            )
            """
        )
        # Seed a default demo user for easy mentor evaluation
        conn.execute(
            "INSERT OR IGNORE INTO users (username, full_name, password_hash) VALUES (?, ?, ?)",
            ("demo", "Demo Reviewer", _hash_password("demo123")),
        )
        conn.commit()


def register_user(username: str, full_name: str, password: str, db_path: str = DB_PATH) -> tuple:
    if not username.strip() or not password.strip():
        return False, "Username and password cannot be empty."
    try:
        with sqlite3.connect(db_path) as conn:
            conn.execute(
                "INSERT INTO users (username, full_name, password_hash) VALUES (?, ?, ?)",
                (username.strip().lower(), full_name.strip() or username.strip(), _hash_password(password)),
            )
            conn.commit()
        return True, "Account created! You can now log in."
    except sqlite3.IntegrityError:
        return False, "Username already exists. Please choose another."


def verify_user(username: str, password: str, db_path: str = DB_PATH) -> tuple:
    with sqlite3.connect(db_path) as conn:
        row = conn.execute(
            "SELECT full_name, password_hash FROM users WHERE username = ?",
            (username.strip().lower(),),
        ).fetchone()
    if row and row[1] == _hash_password(password):
        return True, row[0]
    return False, None
