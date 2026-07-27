import sqlite3
from pathlib import Path


class Database:
    def __init__(self):
        db_path = Path("database")
        db_path.mkdir(exist_ok=True)

        self.db_file = db_path / "jarvis.db"
        self.create_tables()

    def connect(self):
        conn = sqlite3.connect(self.db_file)
        conn.row_factory = sqlite3.Row
        return conn

    def create_tables(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP
        )
        """)

        conn.commit()
        conn.close()

    # ----------------------------
    # User Methods
    # ----------------------------

    def create_user(self, username, email, password_hash):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO users (username, email, password_hash)
        VALUES (?, ?, ?)
        """, (username, email, password_hash))

        conn.commit()
        conn.close()

    def get_user_by_email(self, email):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()
        conn.close()

        return user

    def get_user_by_username(self, username):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )

        user = cursor.fetchone()
        conn.close()

        return user

    def update_last_login(self, user_id):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
        UPDATE users
        SET last_login = CURRENT_TIMESTAMP
        WHERE id = ?
        """, (user_id,))

        conn.commit()
        conn.close()