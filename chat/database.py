import sqlite3
from pathlib import Path

DATABASE_PATH = Path("database/chats.db")


def get_connection():

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DATABASE_PATH)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def initialize_database():

    conn = get_connection()

    cursor = conn.cursor()

    # ----------------------------------------------------
    # Chat Sessions
    # ----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_sessions(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            summary TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # ----------------------------------------------------
    # Chat Messages
    # ----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_messages(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            session_id INTEGER NOT NULL,

            role TEXT NOT NULL,

            content TEXT NOT NULL,

            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(session_id)
            REFERENCES chat_sessions(id)
            ON DELETE CASCADE

        );
    """)

    # ----------------------------------------------------
    # Uploaded Documents
    # ----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS uploaded_documents(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            session_id INTEGER NOT NULL,

            filename TEXT NOT NULL,

            filepath TEXT NOT NULL,

            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(session_id)
            REFERENCES chat_sessions(id)
            ON DELETE CASCADE

        );
    """)

    # ----------------------------------------------------
    # Case Documents (Step 10)
    # ----------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS case_documents(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            session_id INTEGER NOT NULL,

            filename TEXT NOT NULL,

            file_path TEXT NOT NULL,

            document_type TEXT NOT NULL,

            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(session_id)
            REFERENCES chat_sessions(id)
            ON DELETE CASCADE

        );
    """)

    conn.commit()

    conn.close()