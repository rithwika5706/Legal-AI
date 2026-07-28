from chat.database import get_connection


class MessageManager:

    # ---------------------------------------------------------
    # Create
    # ---------------------------------------------------------

    @staticmethod
    def add_message(
        session_id: int,
        role: str,
        content: str,
    ) -> int:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO chat_messages
            (session_id, role, content)
            VALUES (?, ?, ?)
            """,
            (session_id, role, content),
        )

        message_id = cursor.lastrowid

        cursor.execute(
            """
            UPDATE chat_sessions
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (session_id,),
        )

        conn.commit()
        conn.close()

        return int(message_id)

    # ---------------------------------------------------------
    # Read
    # ---------------------------------------------------------

    @staticmethod
    def get_messages(session_id: int):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT
                id,
                role,
                content,
                timestamp
            FROM chat_messages
            WHERE session_id = ?
            ORDER BY timestamp ASC, id ASC
            """,
            (session_id,),
        )

        rows = cursor.fetchall()

        conn.close()

        # Convert sqlite3.Row -> dict
        return [dict(row) for row in rows]

    # ---------------------------------------------------------
    # Delete
    # ---------------------------------------------------------

    @staticmethod
    def delete_messages(session_id: int) -> int:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM chat_messages
            WHERE session_id = ?
            """,
            (session_id,),
        )

        deleted_count = cursor.rowcount

        conn.commit()
        conn.close()

        return deleted_count

