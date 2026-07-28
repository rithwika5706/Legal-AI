from chat.database import get_connection
from models.case_document import CaseDocument


class DocumentManager:

    @staticmethod
    def save_document(
        session_id: int,
        filename: str,
        file_path: str,
        document_type: str,
    ) -> None:

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO case_documents(
                    session_id,
                    filename,
                    file_path,
                    document_type
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    session_id,
                    filename,
                    file_path,
                    document_type,
                ),
            )

            conn.commit()

        finally:
            conn.close()

    @staticmethod
    def get_documents(session_id: int) -> list[CaseDocument]:

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                """
                SELECT *
                FROM case_documents
                WHERE session_id=?
                ORDER BY uploaded_at ASC
                """,
                (session_id,),
            )

            rows = cursor.fetchall()

            return [
                CaseDocument(
                    id=row["id"],
                    session_id=row["session_id"],
                    filename=row["filename"],
                    file_path=row["file_path"],
                    document_type=row["document_type"],
                    uploaded_at=row["uploaded_at"],
                )
                for row in rows
            ]

        finally:
            conn.close()