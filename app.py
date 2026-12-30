from flask import Flask, request, redirect, render_template_string
import psycopg
import os
import time

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "attendance")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "attendance123")

def get_connection():
    return psycopg.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

def initialise_database():
    for attempt in range(30):
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS attendance (
                            id SERIAL PRIMARY KEY,
                            name VARCHAR(100) NOT NULL,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                    """)
            print("Database connected successfully!")
            return
        except psycopg.OperationalError:
            print("Waiting for database...")
            time.sleep(2)

    raise RuntimeError("Could not connect to database")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Attendance Management System</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f2f2;
            text-align: center;
            padding: 40px;
        }
        .container {
            background: white;
            padding: 30px;
            max-width: 550px;
            margin: auto;
            border-radius: 10px;
        }
        input, button {
            padding: 12px;
            margin: 8px;
        }
        button {
            background: #2457a7;
            color: white;
            border: none;
            cursor: pointer;
        }
        li {
            text-align: left;
            padding: 8px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Attendance Management System</h1>
        <p>Record and manage attendance easily.</p>

        <form method="POST" action="/add">
            <input type="text" name="name"
                   placeholder="Enter full name" required>
            <button type="submit">Mark Attendance</button>
        </form>

        <h2>Attendance Records</h2>
        <p>Total Present: {{ records|length }}</p>

        <ul>
        {% for record in records %}
            <li>{{ record[1] }} - {{ record[2] }}</li>
        {% endfor %}
        </ul>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, created_at
                FROM attendance
                ORDER BY id DESC
            """)
            records = cur.fetchall()

    return render_template_string(HTML, records=records)

@app.route("/add", methods=["POST"])
def add_attendance():
    name = request.form.get("name", "").strip()

    if name:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO attendance (name) VALUES (%s)",
                    (name,)
                )

    return redirect("/")

if __name__ == "__main__":
    initialise_database()
    app.run(host="0.0.0.0", port=5000)