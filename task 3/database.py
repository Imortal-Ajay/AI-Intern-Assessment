import sqlite3
import os

# Get the folder where database.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "sample.db")


def connect():
    return sqlite3.connect(DB_NAME)


def initialize():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY,
        name TEXT,
        department TEXT,
        salary INTEGER
    )
    """)

    cursor.execute("DELETE FROM employees")

    cursor.executemany(
        "INSERT INTO employees(name, department, salary) VALUES (?, ?, ?)",
        [
            ("Ajay", "AI", 75000),
            ("Rahul", "Backend", 65000),
            ("Ananya", "Frontend", 70000),
            ("John", "DevOps", 80000),
            ("Sara", "Testing", 60000),
        ],
    )

    conn.commit()
    conn.close()