import sqlite3
import os

DB_NAME = "chat.db"

def init_db():
    """Creates the database and required table if not already present."""
    
    if os.path.exists(DB_NAME):
        return  # DB already exists
    
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            message TEXT,
            decrypted TEXT
        )
    """)
    
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

