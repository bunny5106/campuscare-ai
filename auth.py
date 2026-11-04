import os
import sqlite3
import bcrypt

from database import connect


def register_user(name, email, password, role="student"):
    hashed = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    try:
        with connect() as conn:
            conn.execute("""
                         INSERT INTO users (name, email, password, role)
                         VALUES (?, ?, ?, ?)
                         """, (name, email.lower(), hashed, role))

        return True

    except sqlite3.IntegrityError:
        return False


def login_user(email, password):
    with connect() as conn:
        user = conn.execute("""
                            SELECT id, name, email, password, role
                            FROM users
                            WHERE email = ?
                            """, (email.lower(),)).fetchone()

    if not user:
        return None

    if bcrypt.checkpw(
            password.encode("utf-8"),
            user[3].encode("utf-8")
    ):
        return {
            "id": user[0],
            "name": user[1],
            "email": user[2],
            "role": user[4]
        }

    return None


def create_default_admin():
    email = os.getenv("CAMPUS_ADMIN_EMAIL")
    password = os.getenv("CAMPUS_ADMIN_PASSWORD")

    if not email or not password:
        return

    with connect() as conn:
        existing = conn.execute(
            "SELECT id FROM users WHERE email = ?",
            (email.lower(),)
        ).fetchone()

    if not existing:
        register_user(
            "KL University Administrator",
            email,
            password,
            "admin"
        )