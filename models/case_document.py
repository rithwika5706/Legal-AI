from pydantic import BaseModel


class CaseDocument(BaseModel):
    id: int | None = None

    session_id: int

    filename: str

    file_path: str

    document_type: str = "unknown"

    uploaded_at: str |None = None