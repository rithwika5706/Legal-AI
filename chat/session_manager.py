import json

from chat.database import get_connection


class SessionManager:

    # ---------------------------------------------------------
    # Create
    # ---------------------------------------------------------

    @staticmethod
    def create_session(title: str) -> int:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO chat_sessions(title)
            VALUES(?)
            """,
            (title,),
        )

        conn.commit()

        session_id = cursor.lastrowid

        conn.close()

        return int(session_id)

    # ---------------------------------------------------------
    # Read
    # ---------------------------------------------------------

    @staticmethod
    def get_all_sessions():

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM chat_sessions
            ORDER BY updated_at DESC
            """
        )

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]

    @staticmethod
    def get_session(session_id: int):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM chat_sessions
            WHERE id=?
            """,
            (session_id,),
        )

        row = cursor.fetchone()

        conn.close()

        return dict(row) if row else None

    # ---------------------------------------------------------
    # Update
    # ---------------------------------------------------------

    @staticmethod
    def rename_session(
        session_id: int,
        title: str,
    ) -> None:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE chat_sessions
            SET title=?,
                updated_at=CURRENT_TIMESTAMP
            WHERE id=?
            """,
            (
                title,
                session_id,
            ),
        )

        conn.commit()
        conn.close()

    @staticmethod
    def update_summary(
        session_id: int,
        summary_json: str,
    ) -> None:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE chat_sessions
            SET summary=?,
                updated_at=CURRENT_TIMESTAMP
            WHERE id=?
            """,
            (
                summary_json,
                session_id,
            ),
        )

        conn.commit()
        conn.close()

    # ---------------------------------------------------------
    # Delete
    # ---------------------------------------------------------

    @staticmethod
    def delete_session(session_id: int) -> None:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM chat_messages
            WHERE session_id=?
            """,
            (session_id,),
        )

        cursor.execute(
            """
            DELETE FROM uploaded_documents
            WHERE session_id=?
            """,
            (session_id,),
        )

        cursor.execute(
            """
            DELETE FROM chat_sessions
            WHERE id=?
            """,
            (session_id,),
        )

        conn.commit()
        conn.close()

    # ---------------------------------------------------------
    # Summary
    # ---------------------------------------------------------

    @staticmethod
    def get_summary(session_id: int):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT summary
            FROM chat_sessions
            WHERE id=?
            """,
            (session_id,),
        )

        row = cursor.fetchone()

        conn.close()

        if row is None:
            return None

        summary = row["summary"]

        if not summary:
            return None

        try:
            return json.loads(summary)
        except json.JSONDecodeError:
            return None