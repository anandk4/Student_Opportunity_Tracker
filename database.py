
import sqlite3

with sqlite3.connect("learning_app.db") as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS searches (
            id INTEGER PRIMARY KEY,
            topic TEXT NOT NULL
        )
    """)

    topic = "Machine Learning"
    conn.execute(
        "INSERT INTO searches (topic) VALUES (?)",
        (topic,)
    )

    rows = conn.execute(
        "SELECT id, topic FROM searches ORDER BY id DESC"
    ).fetchall()

print(rows)
