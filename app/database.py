import sqlite3
import os

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect("data/logs.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    level TEXT,
    message TEXT,
    service TEXT,
    timestamp INTEGER
)
""")

conn.commit()