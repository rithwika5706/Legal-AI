from pathlib import Path
import shutil

from chat.database import get_connection
from tools.file_loader import FileLoader

UPLOAD_ROOT = Path("uploads/sessions")


class DocumentService:

    @staticmethod
    def save_documents(session_id, uploaded_files):
        """
        Save uploaded files permanently.

        Returns:
            list[Path]
        """

        if not uploaded_files:
            return []

        session_folder = UPLOAD_ROOT / str(session_id)

        session_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        conn = get_connection()
        cursor = conn.cursor()

        saved_paths = []

        for uploaded_file in uploaded_files:

            destination = session_folder / uploaded_file.name

            # Prevent duplicates
            if destination.exists():
                saved_paths.append(destination)
                continue

            with open(destination, "wb") as f:
                f.write(uploaded_file.getbuffer())

            cursor.execute(
                """
                INSERT INTO uploaded_documents(
                    session_id,
                    filename,
                    filepath
                )
                VALUES(?,?,?)
                """,
                (
                    session_id,
                    uploaded_file.name,
                    str(destination),
                ),
            )

            saved_paths.append(destination)

        conn.commit()
        conn.close()

        return saved_paths

    @staticmethod
    def get_documents(session_id):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM uploaded_documents
            WHERE session_id=?
            ORDER BY uploaded_at ASC
            """,
            (session_id,),
        )

        rows = cursor.fetchall()

        conn.close()

        return rows

    @staticmethod
    def load_documents(session_id):
        """
        Load all previously uploaded files
        and return Document objects.
        """

        rows = DocumentService.get_documents(session_id)

        documents = []

        for index, row in enumerate(rows):

            path = Path(row["filepath"])

            if not path.exists():
                continue

            docs = FileLoader.load(
                path,
                upload_order=index + 1,
            )

            documents.extend(docs)

        return documents

    @staticmethod
    def delete_session_documents(session_id):

        folder = UPLOAD_ROOT / str(session_id)

        if folder.exists():
            shutil.rmtree(folder)

    @staticmethod
    def document_count(session_id):

        return len(
            DocumentService.get_documents(session_id)
        )

    @staticmethod
    def list_document_names(session_id):

        rows = DocumentService.get_documents(session_id)

        return [
            row["filename"]
            for row in rows
        ]