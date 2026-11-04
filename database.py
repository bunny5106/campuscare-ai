import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "campuscare.db"


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_database():
    with connect() as conn:
        conn.executescript("""
                           CREATE TABLE IF NOT EXISTS users (
                                                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                                name TEXT NOT NULL,
                                                                email TEXT UNIQUE NOT NULL,
                                                                password TEXT NOT NULL,
                                                                role TEXT NOT NULL
                           );

                           CREATE TABLE IF NOT EXISTS complaints (
                                                                     id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                                     student_id INTEGER NOT NULL,
                                                                     title TEXT NOT NULL,
                                                                     description TEXT NOT NULL,
                                                                     category TEXT NOT NULL,
                                                                     location TEXT NOT NULL,
                                                                     priority TEXT NOT NULL,
                                                                     predicted_hours REAL NOT NULL,
                                                                     status TEXT DEFAULT 'Pending',
                                                                     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                                                                     FOREIGN KEY(student_id) REFERENCES users(id)
                               );

                           CREATE TABLE IF NOT EXISTS suggestions (
                                                                      id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                                      student_id INTEGER NOT NULL,
                                                                      category TEXT NOT NULL,
                                                                      suggestion TEXT NOT NULL,
                                                                      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                                                                      FOREIGN KEY(student_id) REFERENCES users(id)
                               );

                           CREATE TABLE IF NOT EXISTS academic_records (
                                                                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                                           student_id INTEGER NOT NULL,
                                                                           semester TEXT NOT NULL,
                                                                           subject TEXT NOT NULL,
                                                                           marks REAL NOT NULL,
                                                                           max_marks REAL NOT NULL,
                                                                           attendance REAL NOT NULL,
                                                                           FOREIGN KEY(student_id) REFERENCES users(id)
                               );
                           """)


def save_complaint(student_id, title, description,
                   category, location, priority, hours):
    with connect() as conn:
        conn.execute("""
                     INSERT INTO complaints (
                         student_id, title, description,
                         category, location, priority, predicted_hours
                     ) VALUES (?, ?, ?, ?, ?, ?, ?)
                     """, (
                         student_id, title, description,
                         category, location, priority, hours
                     ))


def get_student_complaints(student_id):
    with connect() as conn:
        return conn.execute("""
                            SELECT id, title, category, location,
                                   priority, predicted_hours, status, created_at
                            FROM complaints
                            WHERE student_id = ?
                            ORDER BY id DESC
                            """, (student_id,)).fetchall()


def get_all_complaints():
    with connect() as conn:
        return conn.execute("""
                            SELECT c.id, u.name, c.title, c.category,
                                   c.location, c.priority, c.predicted_hours,
                                   c.status, c.created_at
                            FROM complaints c
                                     JOIN users u ON c.student_id = u.id
                            ORDER BY c.id DESC
                            """).fetchall()


def update_status(complaint_id, status):
    with connect() as conn:
        conn.execute("""
                     UPDATE complaints
                     SET status = ?
                     WHERE id = ?
                     """, (status, complaint_id))


def save_suggestion(student_id, category, suggestion):
    with connect() as conn:
        conn.execute("""
                     INSERT INTO suggestions (student_id, category, suggestion)
                     VALUES (?, ?, ?)
                     """, (student_id, category, suggestion))


def get_suggestions():
    with connect() as conn:
        return conn.execute("""
                            SELECT s.id, u.name, s.category,
                                   s.suggestion, s.created_at
                            FROM suggestions s
                                     JOIN users u ON s.student_id = u.id
                            ORDER BY s.id DESC
                            """).fetchall()


def get_student_academics(student_id):
    with connect() as conn:
        return conn.execute("""
                            SELECT semester, subject, marks, max_marks, attendance
                            FROM academic_records
                            WHERE student_id = ?
                            ORDER BY semester, subject
                            """, (student_id,)).fetchall()


def save_academic_record(student_id, semester, subject,
                         marks, max_marks, attendance):
    with connect() as conn:
        conn.execute("""
                     INSERT INTO academic_records (
                         student_id, semester, subject,
                         marks, max_marks, attendance
                     ) VALUES (?, ?, ?, ?, ?, ?)
                     """, (
                         student_id, semester, subject,
                         marks, max_marks, attendance
                     ))


def get_all_academics():
    with connect() as conn:
        return conn.execute("""
                            SELECT u.name, u.email, a.semester, a.subject,
                                   a.marks, a.max_marks, a.attendance
                            FROM academic_records a
                                     JOIN users u ON a.student_id = u.id
                            ORDER BY u.name, a.semester
                            """).fetchall()