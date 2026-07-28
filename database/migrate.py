from pathlib import Path
import sqlite3

DB_PATH = Path("database/chats.db")


def add_summary_column():
    """
    Adds the 'summary' column to the sessions table if it does not already exist.
    """

    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            ALTER TABLE sessions
            ADD COLUMN summary TEXT
            """
        )

        print("✓ Added 'summary' column.")

    except sqlite3.OperationalError as e:

        if "duplicate column name" in str(e).lower():
            print("✓ 'summary' column already exists.")
        else:
            raise

    finally:
        conn.commit()
        conn.close()


def main():
    add_summary_column()


if __name__ == "__main__":
    main()